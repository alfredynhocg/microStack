from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_current_user_info
from app.crud.sucursal import (
    create_sucursal,
    delete_sucursal,
    get_sucursal,
    get_sucursales,
    update_sucursal,
)
from app.db.session import get_db
from app.schemas.sucursal import SucursalCreate, SucursalResponse, SucursalUpdate

router = APIRouter(prefix="/sucursales", tags=["Sucursales"])


@router.get("/", response_model=list[SucursalResponse], summary="Listar sucursales")
async def list_sucursales(
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    return await get_sucursales(db)


@router.post(
    "/",
    response_model=SucursalResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Crear sucursal",
)
async def create(
    sucursal_in: SucursalCreate,
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    return await create_sucursal(db, sucursal_in)


@router.get("/{id_sucursal}", response_model=SucursalResponse, summary="Obtener sucursal")
async def get_one(
    id_sucursal: int,
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    sucursal = await get_sucursal(db, id_sucursal)
    if not sucursal:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sucursal no encontrada")
    return sucursal


@router.patch("/{id_sucursal}", response_model=SucursalResponse, summary="Actualizar sucursal")
async def update(
    id_sucursal: int,
    sucursal_in: SucursalUpdate,
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    sucursal = await get_sucursal(db, id_sucursal)
    if not sucursal:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sucursal no encontrada")
    return await update_sucursal(db, sucursal, sucursal_in)


@router.delete(
    "/{id_sucursal}", status_code=status.HTTP_204_NO_CONTENT, summary="Eliminar sucursal"
)
async def remove(
    id_sucursal: int,
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    sucursal = await get_sucursal(db, id_sucursal)
    if not sucursal:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sucursal no encontrada")
    await delete_sucursal(db, sucursal)
