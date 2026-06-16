from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_current_user_info
from app.crud.producto import (
    create_producto,
    delete_producto,
    get_producto,
    get_productos,
    update_producto,
)
from app.db.session import get_db
from app.schemas.producto import ProductoCreate, ProductoResponse, ProductoUpdate

router = APIRouter(prefix="/productos", tags=["Productos"])


@router.get("/", response_model=list[ProductoResponse], summary="Listar productos")
async def list_productos(
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    return await get_productos(db)


@router.post(
    "/",
    response_model=ProductoResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Crear producto",
)
async def create(
    producto_in: ProductoCreate,
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    return await create_producto(db, producto_in)


@router.get("/{id_producto}", response_model=ProductoResponse, summary="Obtener producto")
async def get_one(
    id_producto: int,
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    producto = await get_producto(db, id_producto)
    if not producto:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")
    return producto


@router.patch("/{id_producto}", response_model=ProductoResponse, summary="Actualizar producto")
async def update(
    id_producto: int,
    producto_in: ProductoUpdate,
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    producto = await get_producto(db, id_producto)
    if not producto:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")
    return await update_producto(db, producto, producto_in)


@router.delete(
    "/{id_producto}", status_code=status.HTTP_204_NO_CONTENT, summary="Eliminar producto"
)
async def remove(
    id_producto: int,
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    producto = await get_producto(db, id_producto)
    if not producto:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")
    await delete_producto(db, producto)
