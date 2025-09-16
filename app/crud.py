from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

from models import ORM_OBJ, ORM_CLS


async def get_item_by_id(session: AsyncSession, orm_cls: ORM_CLS, item_id: int):
    """Получение ORM-модели по ID"""
    orm_obj = await session.get(orm_cls, item_id)
    if orm_obj is None:
        raise HTTPException(status_code=404, detail="Данная ORM-модель не найдена!")
    return orm_obj


async def add_item(session: AsyncSession, orm_item: ORM_OBJ):
    """Добавляет запись и коммитит в Базу данных"""
    session.add(orm_item)
    try:
        await session.commit()
    except IntegrityError:
        raise HTTPException(status_code=409, detail="Такой объект уже существует!")


async def delete_item(session: AsyncSession, orm_item: ORM_OBJ):
    """Удаляет запись из Базы данных"""
    await session.delete(orm_item)
    await session.commit()

