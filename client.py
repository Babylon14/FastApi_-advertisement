import aiohttp
import asyncio


"""Асинхронная ТОЧКА ВХОДА"""
async def main():
    async with aiohttp.ClientSession() as session:

        # Создание пользователя
        async with session.post(
            url="http://localhost:8000/v1/user",
            json={
                "name": "Antony Corn",
                "password": "test_password"
            }
        ) as response:
            result = await response.json()
            print("Создание пользователя:", result)
            print(f"Статус: {response.status}")
            print("-" * 50)


        # Логин пользователя
        async with session.post(
            url="http://localhost:8000/v1/login",
            json={
                "name": "Antony Corn",
                "password": "test_password"
            }
        ) as response:
            result = await response.json()
            print("Логин:", result)
            print(f"Статус: {response.status}")
            
            
            token = result.get("token")  
            print(f"Токен: {token}")
            print("-" * 50)


        # Создание объявления (с токеном в заголовке)
        async with session.post(
            url="http://localhost:8000/v1/advertisement",
            json={
                "title": "Уборка гаража",
                "description": "Услуги по уборке гаража",
                "price": 5560.00,
                "owner": "Уборка+"
            },
            headers={"x-token": token}
        ) as response:
            result = await response.json()
            print("Создание объявления:", result)
            print(f"Статус: {response.status}")
            print("-" * 50)


        # Поиск объявлений
        async with session.get(
            url="http://localhost:8000/v1/advertisement",
            params={
                "title": "Уборка гаража",
                "description": "Услуги по уборке гаража", 
                "price": 5560.00,
                "owner": "Уборка+"
            }
        ) as response:
            result = await response.json()
            print("Поиск объявлений:", result)
            print(f"Статус: {response.status}")
            print("-" * 50)


        # Получение конкретного объявления
        async with session.get(
            url="http://localhost:8000/v1/advertisement/1"  
        ) as response:
            result = await response.json()
            print("Получение объявления:", result)
            print(f"Статус: {response.status}")


# Запуск асинхронной функции
asyncio.run(main())


