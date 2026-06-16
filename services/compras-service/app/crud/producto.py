from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.producto import Producto
from app.schemas.producto import ProductoCreate, ProductoUpdate


async def get_productos(db: AsyncSession) -> list[Producto]:
    result = await db.execute(select(Producto))
    return list(result.scalars().all())


async def get_producto(db: AsyncSession, id_producto: int) -> Producto | None:
    result = await db.execute(select(Producto).where(Producto.id_producto == id_producto))
    return result.scalar_one_or_none()


async def create_producto(db: AsyncSession, producto_in: ProductoCreate) -> Producto:
    producto = Producto(**producto_in.model_dump())
    db.add(producto)
    await db.flush()
    await db.refresh(producto)
    return producto


async def update_producto(
    db: AsyncSession, producto: Producto, producto_in: ProductoUpdate
) -> Producto:
    update_data = producto_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(producto, field, value)
    await db.flush()
    await db.refresh(producto)
    return producto


async def delete_producto(db: AsyncSession, producto: Producto) -> None:
    await db.delete(producto)
    await db.flush()
