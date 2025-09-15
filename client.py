import aiohttp
import asyncio


"""Асинхронная ТОЧКА ВХОДА"""
async def main():
    async with aiohttp.ClientSession() as session:
        async with session.get("http://localhost:8000/") as response:
            print(await response.json())
            print(f"Статус: {response.status}")


asyncio.run(main())



