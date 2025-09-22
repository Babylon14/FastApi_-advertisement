import aiohttp
import asyncio


# """Асинхронная ТОЧКА ВХОДА"""
# async def main():
#     async with aiohttp.ClientSession() as session:
#         async with session.post(
#             url="http://localhost:8000/v1/login",
#             json={
#                 "name": "Antony Corn",
#                 "password": "test_password"
#             }
#         ) as response:
              
#             print(await response.json())
#             print(f"Статус: {response.status}")
#             token = response.json()["token"]

# asyncio.run(main())


# token = response.json()["token"]

# """Асинхронная ТОЧКА ВХОДА"""
# async def main():
#     async with aiohttp.ClientSession() as session:
#         async with session.post(
#             url="http://localhost:8000/v1/advertisement",
#             json={
#                 "title": "Уборка гаража",
#                 "description": "Услуги по уборке гаража",
#                 "price": 5560.00,
#                 "owner": "Уборка+"
#                 },
#             headers={"x-token": token}
#             ) as response:
              
#             print(await response.json())
#             print(f"Статус: {response.status}")


# asyncio.run(main())


# """Асинхронная ТОЧКА ВХОДА"""
# async def main():
#     async with aiohttp.ClientSession() as session:
#         async with session.patch(
#             url="http://localhost:8000/v1/advertisement/6",
#             json={
#                 "title": "Уборка ВСЕГО и ВСЯ!",
#                 "price": 100000.00,
#                 }
#             ) as response:
              
#             print(await response.json())
#             print(f"Статус: {response.status}")


# asyncio.run(main())


# """Асинхронная ТОЧКА ВХОДА"""
# async def main():
#     async with aiohttp.ClientSession() as session:
#         async with session.delete(
#             url="http://localhost:8000/v1/advertisement/2") as response:
              
#             print(await response.json())
#             print(f"Статус: {response.status}")


# asyncio.run(main())

