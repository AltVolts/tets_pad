from functools import lru_cache

from fastapi import Depends
from fastapi.encoders import jsonable_encoder

from models import Role
from repositories.base_repository import AbstractStorage
from repositories.role_repository import get_role_repository
from schemas.role_schema import RoleCreate, RoleUpdate


class RoleService:
    def __init__(self, db: AbstractStorage):
        self.db = db

    async def create_role(self, role: RoleCreate):
        role_dict = role.model_dump()
        role = await self.db.add_one(data=role_dict)

        return role

    async def get_role(self, role_id: int):
        filter_stm = (Role.id == role_id)
        role = await self.db.get_one(filter_condition=filter_stm)

        return role

    async def get_roles(self):
        roles = await self.db.find_all()

        return roles

    async def update_role(self, role_id: int, role_fields: RoleUpdate):
        role_in_db = await self.get_role(role_id=role_id)
        if not role_in_db:
            return None

        role_fields = jsonable_encoder(role_fields)
        await self.db.update(role_id=role_id, role_fields=role_fields)

        return await self.get_role(role_id=role_id)

    async def delete_role(self, role_id: int):
        role_in_db = await self.get_role(role_id=role_id)
        if not role_in_db:
            return None

        await self.db.delete(obj_id=role_id)

        return f'Role with id <{role_id}> has been deleted'


@lru_cache()
def get_role_service(
        db: AbstractStorage = Depends(get_role_repository)
) -> RoleService:
    return RoleService(db)
