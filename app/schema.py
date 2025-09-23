from datetime import datetime
from pydantic import BaseModel
from typing import Optional
from uuid import UUID


class BaseUserRequest(BaseModel):
    """Базовый класс с информацией о Пользователе"""
    name: str
    password: str


class IdResponse(BaseModel):
    """Ответные ID-данные"""
    id: int


class CreateAdvertisementRequest(BaseModel):
    """Входящие данные на POST-запрос"""
    title: str
    description: str
    price: float
    owner: str


class GetAdvertisementResponse(BaseModel):
    """Ответные данные на GET-запрос"""
    id: int
    title: str
    description: str
    price: float
    owner: str
    created_at: datetime


class SearchAdvertisementResponse(BaseModel):
    """Ответные данные на Get-поиск по полям"""
    advertisements: list[int]


class UpdateAdvertisementRequest(BaseModel):
    """Входящие данные на PATCH-запрос"""
    title: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    owner: Optional[str] = None

    
class LoginRequest(BaseUserRequest):
    """Входящие данные на вход/логин пользователя в систему"""
    pass


class LoginResponse(BaseModel):
    """Ответные данные в виде токена, на вход/логин пользователя в систему"""
    token: UUID


class CreateUserRequest(BaseUserRequest):
    """Входящий данные при Создании пользователя (имя/пароль)"""
    pass


class CreateUserResponse(IdResponse):
    """Входящий данные при Создании пользователя (id пользователя)"""
    pass


class GetUserResponse(BaseModel):
    """Ответные данные на GET-запрос Пользователя"""
    id: int
    name: str
    password: str
    role: float


class UpdateUserRequest(BaseModel):
    """Входящие данные на PATCH-запрос Пользователя"""
    name: Optional[str] = None
    password: Optional[str] = None


