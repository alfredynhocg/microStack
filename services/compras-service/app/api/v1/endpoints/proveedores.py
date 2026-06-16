from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_current_user_info
from app.crud.proveedor import (
    create_proveedor,
    delete_proveedor,
    get_proveedor,
    get_proveedores,
    update_proveedor,
)
from app.db.session import get_db
from app.schemas.proveedor import ProveedorCreate, ProveedorResponse, ProveedorUpdate

router = APIRouter(prefix="/proveedores", tags=["Proveedores"])


@router.get("/", response_model=list[ProveedorResponse], summary="Listar proveedores")
async def list_proveedores(
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    return await get_proveedores(db)


@router.post(
    "/",
    response_model=ProveedorResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Crear proveedor",
)
async def create(
    proveedor_in: ProveedorCreate,
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    return await create_proveedor(db, proveedor_in)


@router.get("/{id_proveedor}", response_model=ProveedorResponse, summary="Obtener proveedor")
async def get_one(
    id_proveedor: int,
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    proveedor = await get_proveedor(db, id_proveedor)
    if not proveedor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Proveedor no encontrado")
    return proveedor


@router.patch("/{id_proveedor}", response_model=ProveedorResponse, summary="Actualizar proveedor")
async def update(
    id_proveedor: int,
    proveedor_in: ProveedorUpdate,
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    proveedor = await get_proveedor(db, id_proveedor)
    if not proveedor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Proveedor no encontrado")
    return await update_proveedor(db, proveedor, proveedor_in)


@router.delete(
    "/{id_proveedor}", status_code=status.HTTP_204_NO_CONTENT, summary="Eliminar proveedor"
)
async def remove(
    id_proveedor: int,
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    proveedor = await get_proveedor(db, id_proveedor)
    if not proveedor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Proveedor no encontrado")
    await delete_proveedor(db, proveedor)
