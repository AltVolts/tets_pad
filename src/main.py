import logging
from contextlib import asynccontextmanager
from http import HTTPStatus

import uvicorn
from fastapi import FastAPI, APIRouter, Depends, HTTPException
from fastapi.responses import ORJSONResponse

from fastapi_offline import FastAPIOffline

from db.postgres import create_database, purge_database
from logger import LOGGING
from schemas import RoleCreate
from services.role_service import RoleService, get_role_service


@asynccontextmanager
async def lifespan(fast_api: FastAPI):
    from db.postgres import Base
    # await create_database()
    yield
    # await purge_database()


app = FastAPIOffline(
    title="test planshet",
    default_response_class=ORJSONResponse,
    lifespan=lifespan,
)


main_router = APIRouter(prefix="/api", tags=["api"])

@main_router.get("/hello")
async def hello():
    return {"hello": "world"}


@main_router.get("/role/{role_id}")
async def create_role(role_id: int, role_service: RoleService = Depends(get_role_service)):
    try:
        role = await role_service.get_role(role_id)
        if not role:
            raise HTTPException(status_code=HTTPStatus.NOT_FOUND, detail='Role Not found')
        return role
    except Exception as e:
        raise HTTPException(status_code=HTTPStatus.INTERNAL_SERVER_ERROR, detail='Details - {}'.format(e))


@main_router.post("/role")
async def create_role(role: RoleCreate, role_service: RoleService = Depends(get_role_service)):
    try:
        role = await role_service.create_role(role)
        return role.id
    except Exception as e:
        raise HTTPException(status_code=HTTPStatus.INTERNAL_SERVER_ERROR, detail='Details - {}'.format(e))


app.include_router(main_router)


if __name__ == '__main__':
    uvicorn.run(
        'main:app',
        port=8000,
        log_config=LOGGING,
        log_level=logging.DEBUG,
        reload=True
    )
