from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_current_user_info
from app.crud.compra import create_compra, get_compra, get_compras, update_compra_estado
from app.crud.producto import get_producto
from app.crud.proveedor import get_proveedor
from app.crud.sucursal import get_sucursal
from app.db.session import get_db
from app.schemas.compra import CompraCreate, CompraEstadoUpdate, CompraResponse

router = APIRouter(prefix="/compras", tags=["Compras"])


@router.get("/", response_model=list[CompraResponse], summary="Listar compras")
async def list_compras(
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    return await get_compras(db)


@router.post(
    "/",
    response_model=CompraResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Registrar compra con detalle y bonificaciones",
)
async def create(
    compra_in: CompraCreate,
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    if not await get_proveedor(db, compra_in.id_proveedor):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Proveedor no encontrado")
    if not await get_sucursal(db, compra_in.id_sucursal):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sucursal no encontrada")

    productos_referenciados = {detalle.id_producto for detalle in compra_in.detalles} | {
        bonificacion.id_producto for bonificacion in compra_in.bonificaciones
    }
    for id_producto in productos_referenciados:
        if not await get_producto(db, id_producto):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Producto {id_producto} no encontrado",
            )

    return await create_compra(db, compra_in)


@router.get("/{id_compra}", response_model=CompraResponse, summary="Obtener compra")
async def get_one(
    id_compra: int,
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    compra = await get_compra(db, id_compra)
    if not compra:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Compra no encontrada")
    return compra


@router.patch("/{id_compra}/estado", response_model=CompraResponse, summary="Actualizar estado de compra")
async def update_estado(
    id_compra: int,
    estado_in: CompraEstadoUpdate,
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    compra = await get_compra(db, id_compra)
    if not compra:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Compra no encontrada")
    return await update_compra_estado(db, compra, estado_in)
