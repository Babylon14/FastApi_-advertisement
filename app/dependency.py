import uuid
import datetime
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated, AsyncGenerator
from fastapi import Depends, HTTPException, Header

from models import Session, Token
from config import TOKEN_TTL_SEC


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """Запрос на Сессию"""

    async with Session() as session:
        yield session

SessionDependency = Annotated[AsyncSession, Depends(get_session, use_cache=True)]


async def get_token(session: SessionDependency, x_token: Annotated[uuid.UUID, Header()]):
    """Запрос на Токен"""
    
    query = select(Token).where(
        Token.token == x_token,
        Token.created_at >= (datetime.datetime.now() - datetime.timedelta(seconds=TOKEN_TTL_SEC)) 
    )
    token = await session.scalar(query)
    if token is None:
        raise HTTPException(status_code=401, detail="Токен не найден!")
    return token

TokenDependency = Annotated[Token, Depends(get_token)]

