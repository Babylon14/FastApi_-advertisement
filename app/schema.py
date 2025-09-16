from datetime import datetime
from pydantic import BaseModel
from typing import Optional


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
    owner: Optional[float] = None

    