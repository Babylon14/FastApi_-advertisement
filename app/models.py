from datetime import datetime
from decimal import Decimal
from sqlalchemy import Numeric, Integer, String, DateTime, func, ForeignKey
from sqlalchemy.dialects.postgresql import UUID 
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncAttrs
import uuid
import config

from custom_types import ROLE


"""Создание движка и сессии"""
engine = create_async_engine(config.ASYNC_DSN)
Session = async_sessionmaker(bind=engine, expire_on_commit=False)


class Base(DeclarativeBase, AsyncAttrs):
    """Базовый класс"""

    @property
    def id_dict(self):
        return {"id": self.id}


class Advertisement(Base):
    """Модель Реклама"""
    __tablename__ = "advertisements"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String, index=True)
    description: Mapped[str] = mapped_column(String)
    price: Mapped[Decimal] = mapped_column(Numeric(precision=8, scale=2), default=Decimal("0.00"))
    owner: Mapped[str] = mapped_column(String)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    user: Mapped["User"] = relationship("User", lazy="joined", back_populates="advertisements")

    def __repr__(self):
        return f"<Advertisement(id={self.id}, title={self.title!r}, price={self.price})>"
    
    @property
    def format_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "price": float(self.price),
            "owner": self.owner,
            "created_at": self.created_at.isoformat(),
            "user_id": self.user_id
        }


class User(Base):
    """Модель Пользователь"""
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, unique=True, index=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String, nullable=False)
    role: Mapped[ROLE] = mapped_column(String, default="user")

    tokens: Mapped[list["Token"]] = relationship("Token", lazy="joined", back_populates="user")
    advertisements: Mapped[list["Advertisement"]] = relationship(
        "Advertisement", lazy="joined", back_populates="user")

    @property
    def format_dict(self):
        return {"id": self.id, "name": self.name}


class Token(Base):
    """Модель Токен"""
    __tablename__ = "tokens"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    token: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), unique=True, server_default=func.gen_random_uuid()
    )
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))  
    user: Mapped["User"] = relationship("User", lazy="joined", back_populates="tokens")  

    @property
    def format_dict(self):
        return {"token": str(self.token)}


"""Типизация ORM-моделей"""
ORM_OBJ = Advertisement | User | Token
ORM_CLS = type[Advertisement] | type[User] | type[Token]


async def init_orm():
    """Инициализация ORM"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    
async def close_orm():
    """Закрытие ORM"""
    await engine.dispose()


