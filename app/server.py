from fastapi import FastAPI

from lifespan import lifespan
from schema import (IdResponse, CreateAdvertisementRequest, GetAdvertisementResponse,
                    SearchAdvertisementResponse, UpdateAdvertisementRequest)
from dependency import SessionDependency


app = FastAPI(
    title="Объявления",
    description="Сервис объявлений купли/продажи",
    lifespan=lifespan
)


@app.get(path="/")
async def cmd_start():
    """Функция-приветствие"""
    return {"Сообщение": "Добро пожаловать на сайт объявлений купли/продаж!"}


@app.post(path="/v1/advertisement", response_model=IdResponse)
async def create_advertisement(session: SessionDependency, item: CreateAdvertisementRequest):
    """Создание Рекламы"""

    return {"id": 1}


@app.get(path="/v1/advertisement{advertisement_id}", response_model=GetAdvertisementResponse)
async def get_advertisement(session: SessionDependency, advertisement_id: int):
    """Получение Рекламы"""

    pass


@app.get(path="/v1/advertisement?{query_string}/", response_model=SearchAdvertisementResponse)
async def search_advertisement(
    session: SessionDependency, title: str, price: float, owner: str):
    """Поиск Рекламы по полям"""

    return {"advertisements": [1, 2, 3, 4, 5]}


@app.patch(path="/v1/advertisement/{advertisement_id}", response_model=IdResponse)
async def patch_advertisement(
    session: SessionDependency, advertisement_id: int, item: UpdateAdvertisementRequest):
    """Обновление Рекламы"""

    return {"id": advertisement_id}


@app.delete(path="/v1//advertisement/{advertisement_id}", response_model=IdResponse)
async def delete_advertisement(session: SessionDependency, advertisement_id: int):
    """Удаление Рекламы"""

    return {"id": advertisement_id}


