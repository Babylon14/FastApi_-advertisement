from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated, AsyncGenerator
from fastapi import Depends

from models import Session


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with Session() as session:
        yield session


SessionDependency = Annotated[AsyncSession, Depends(get_session)]

