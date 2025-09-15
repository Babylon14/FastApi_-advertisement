from fastapi import FastAPI

from lifespan import lifespan


app = FastAPI(
    title="Объявления",
    description="Сервис объявлений купли/продажи",
    lifespan=lifespan
)


@app.get("/")
async def cmd_start():
    '''Функция-приветствие'''
    return {"Сообщение": "Добро пожаловать на сайт объявлений купли/продаж!"}


