from fastapi import FastAPI


app = FastAPI(
    title="Объявления",
    description="Сервис объявлений купли/продажи"
)


@app.get("/")
async def cmd_start():
    '''Функция-приветствие'''
    return {"Сообщение": "Добро пожаловать на сайт объявлений купли/продаж!"}


