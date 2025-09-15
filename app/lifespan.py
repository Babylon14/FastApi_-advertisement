from fastapi import FastAPI
from contextlib import asynccontextmanager

from models import init_orm, close_orm


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Жизненный цикл работы приложения"""
    print("Стартуем...")
    await init_orm()
    yield
    await close_orm()
    print("Завершаем работу...")






