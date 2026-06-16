from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.db.models.bonificacion_compra import BonificacionCompra
from app.db.models.compra import Compra
from app.db.models.detalle_compra import DetalleCompra
from app.schemas.compra import CompraCreate, CompraEstadoUpdate

_COMPRA_OPTIONS = (selectinload(Compra.detalles), selectinload(Compra.bonificaciones))


async def get_compras(db: AsyncSession) -> list[Compra]:
    result = await db.execute(select(Compra).options(*_COMPRA_OPTIONS))
    return list(result.scalars().all())


async def get_compra(db: AsyncSession, id_compra: int) -> Compra | None:
    result = await db.execute(
        select(Compra).where(Compra.id_compra == id_compra).options(*_COMPRA_OPTIONS)
    )
    return result.scalar_one_or_none()


async def create_compra(db: AsyncSession, compra_in: CompraCreate) -> Compra:
    detalles = [
        DetalleCompra(
            id_producto=detalle.id_producto,
            cantidad=detalle.cantidad,
            precio=detalle.precio,
            subtotal=detalle.cantidad * detalle.precio,
        )
        for detalle in compra_in.detalles
    ]
    bonificaciones = [
        BonificacionCompra(
            id_producto=bonificacion.id_producto,
            cantidad_gratis=bonificacion.cantidad_gratis,
        )
        for bonificacion in compra_in.bonificaciones
    ]

    subtotal = sum(detalle.subtotal for detalle in detalles)
    total = subtotal - compra_in.descuento

    compra = Compra(
        id_proveedor=compra_in.id_proveedor,
        id_sucursal=compra_in.id_sucursal,
        subtotal=subtotal,
        descuento=compra_in.descuento,
        total=total,
        detalles=detalles,
        bonificaciones=bonificaciones,
    )
    db.add(compra)
    await db.flush()
    await db.refresh(compra, attribute_names=["detalles", "bonificaciones"])
    return compra


async def update_compra_estado(
    db: AsyncSession, compra: Compra, estado_in: CompraEstadoUpdate
) -> Compra:
    compra.estado = estado_in.estado
    await db.flush()
    await db.refresh(compra)
    return compra
