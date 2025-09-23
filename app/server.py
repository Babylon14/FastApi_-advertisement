from fastapi import FastAPI, HTTPException
from sqlalchemy import select

from lifespan import lifespan
from schema import (IdResponse, CreateAdvertisementRequest, GetAdvertisementResponse,
                    SearchAdvertisementResponse, UpdateAdvertisementRequest,
                    LoginRequest, LoginResponse, CreateUserRequest, CreateUserResponse,
                    GetUserResponse, UpdateUserRequest)

from dependency import SessionDependency, TokenDependency
from models import Advertisement, User, Token
import crud, auth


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
async def create_advertisement(
    session: SessionDependency, token: TokenDependency, item: CreateAdvertisementRequest):
    """Создание Рекламы"""

    advertisement = Advertisement(
        title=item.title,
        description=item.description,
        price=item.price,
        owner=item.owner,
        user_id=token.user_id
    )
    await crud.add_item(session=session, orm_item=advertisement)
    return advertisement.id_dict


@app.get(path="/v1/advertisement/{advertisement_id}", response_model=GetAdvertisementResponse)
async def get_advertisement(session: SessionDependency, token: TokenDependency, advertisement_id: int):
    """Получение Рекламы"""

    advertisement = await crud.get_item_by_id(
        session=session, orm_cls=Advertisement, item_id=advertisement_id)
    if token.user.role == "admin" or advertisement.user_id == token.user_id:
        return advertisement.format_dict
    raise HTTPException(status_code=403, detail="У вас недостаточно прав для выполнения операции!")


@app.get(path="/v1/advertisement", response_model=SearchAdvertisementResponse)
async def search_advertisement(session: SessionDependency, token: TokenDependency,
    title: str = None, description: str = None, price: float = None, owner: str = None):
    """Поиск Рекламы по полям"""
    
    query = select(Advertisement)

    if title is not None:
        query = query.where(Advertisement.title == title)
    if description is not None:
        query = query.where(Advertisement.description == description)
    if price is not None:
        query = query.where(Advertisement.price == price)
    if owner is not None:
        query = query.where(Advertisement.owner == owner)

    advertisements = await session.scalars(query.limit(10.000))
    return {"advertisements": [advertisement.id for advertisement in advertisements]}


@app.patch(path="/v1/advertisement/{advertisement_id}", response_model=IdResponse)
async def patch_advertisement(
    session: SessionDependency, token: TokenDependency, advertisement_id: int, item: UpdateAdvertisementRequest):
    """Обновление Рекламы"""

    advertisement = await crud.get_item_by_id(
        session=session, orm_cls=Advertisement, item_id=advertisement_id)
    
    if token.user.role == "admin" or advertisement.user_id == token.user_id:
        if item.title is not None:
            advertisement.title = item.title
        if item.description is not None:
            advertisement.description = item.description
        if item.price is not None:
            advertisement.price = item.price
        if item.owner is not None:
            advertisement.owner = item.owner

        await crud.add_item(session=session, orm_item=advertisement)
        return advertisement.id_dict
    raise HTTPException(status_code=403, detail="У вас недостаточно прав для выполнения операции!")
    

@app.delete(path="/v1/advertisement/{advertisement_id}", response_model=IdResponse)
async def delete_advertisement(session: SessionDependency, token: TokenDependency, advertisement_id: int):
    """Удаление Рекламы"""

    advertisement = await crud.get_item_by_id(
        session=session, orm_cls=Advertisement, item_id=advertisement_id)
    if token.user.role == "admin" or advertisement.user_id == token.user_id:
        await crud.delete_item(session=session, orm_item=advertisement)
        return advertisement.id_dict
    raise HTTPException(status_code=403, detail="У вас недостаточно прав для выполнения операции!")


@app.post(path="/v1/login", tags=["login"], response_model=LoginResponse)
async def login_user(session: SessionDependency, login_data: LoginRequest):
    """Логин Пользователя"""

    query = select(User).where(User.name == login_data.name)
    user = await session.scalar(query)

    if user is None:
        raise HTTPException(status_code=401, detail="Неверные учетные данные логина!")
    if not auth.check_password(login_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Неверные учетные данные пароля!")
    
    token = Token(user_id=user.id)
    await crud.add_item(session=session, orm_item=token)
    return token.format_dict


@app.post(path="/v1/user", tags=["user"], response_model=CreateUserResponse)
async def create_user(session:SessionDependency, user_data: CreateUserRequest):
    """Создание Пользователя"""

    hashed_password = auth.hash_password(user_data.password)
    
    user_orm_obj = User(
        name=user_data.name,
        hashed_password=hashed_password
    )
    await crud.add_item(session=session, orm_item=user_orm_obj)
    return user_orm_obj.id_dict


@app.get(path="/v1/user/{user_id}", response_model=GetUserResponse)
async def get_user(session: SessionDependency, user_id: int):
    """Получение Пользователя"""

    user = await crud.get_item_by_id(session=session, orm_cls=User, item_id=user_id)
    return user.format_dict
    

@app.patch(path="/v1/user/{user_id}", response_model=IdResponse)
async def patch_user(
    session: SessionDependency, token: TokenDependency, user_id: int, item: UpdateUserRequest):
    """Обновление Пользователя"""

    user = await crud.get_item_by_id(session=session, orm_cls=User, item_id=user_id)
    if token.user.role == "admin" or user.id == token.user_id:
        if user.name is not None:
            user.name = item.name
        if user.password is not None:
            user.password = item.password
        await crud.add_item(session=session, orm_item=user)
        return user.id_dict
    raise HTTPException(status_code=403, detail="У вас недостаточно прав для выполнения операции!")


@app.delete(path="/v1/user/{user_id}", response_model=IdResponse)
async def delete_user(session: SessionDependency, token: TokenDependency, user_id: int):
    """Удаление Пользоввателя"""

    user = await crud.get_item_by_id(
        session=session, orm_cls=User, item_id=user_id)
    if token.user.role == "admin" or user.id == token.user_id:
        await crud.delete_item(session=session, orm_item=user)
        return user.id_dict
    raise HTTPException(status_code=403, detail="У вас недостаточно прав для выполнения операции!")
    



