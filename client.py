import aiohttp
import asyncio


"""Асинхронная ТОЧКА ВХОДА"""
async def main():
    async with aiohttp.ClientSession() as session:
        async with session.get(
            url="http://localhost:8000/v1/advertisement/3",
            json={
                "title": "Уборка территории",
                "description": "Услуги по уборке территории двора",
                "price": 5560.27,
                "owner": "Уборка+"
                }
            ) as response:
              
            print(await response.json())
            print(f"Статус: {response.status}")


asyncio.run(main())



