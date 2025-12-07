from functools import lru_cache

from fastapi import Depends
from sqlalchemy import update, delete
from sqlalchemy.ext.asyncio import AsyncSession

from db.postgres import get_session
from models import Role
from repositories.base_repository import SQLAlchemyRepository, AbstractStorage


class RoleRepository(SQLAlchemyRepository):
    def __init__(self, session: AsyncSession):
        self.session = session
        self.model = Role

    async def update(self, role_id: int, role_fields: dict) -> None:
        stmt = (
            update(self.model)
            .where(self.model.id == role_id)
            .values(**role_fields)
        )
        await self.session.execute(stmt)


    async def delete(self, obj_id: int):
        stmt = delete(self.model).where(self.model.id == obj_id)
        await self.session.execute(stmt)



@lru_cache()
def get_role_repository(
        session: AsyncSession = Depends(get_session)
) -> AbstractStorage:
    return RoleRepository(session)
