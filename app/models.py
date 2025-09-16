from datetime import datetime
from decimal import Decimal
from sqlalchemy import Numeric, Integer, String, Text, DateTime, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncAttrs

import config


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
            "created_at": self.created_at.isoformat()
        }


async def init_orm():
    """Инициализация ORM"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    
async def close_orm():
    """Закрытие ORM"""
    await engine.dispose()


"""Типизация ORM-моделей"""
ORM_OBJ = Advertisement
ORM_CLS = type[Advertisement]

