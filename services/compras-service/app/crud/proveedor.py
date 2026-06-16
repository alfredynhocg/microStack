from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.proveedor import Proveedor
from app.schemas.proveedor import ProveedorCreate, ProveedorUpdate


async def get_proveedores(db: AsyncSession) -> list[Proveedor]:
    result = await db.execute(select(Proveedor))
    return list(result.scalars().all())


async def get_proveedor(db: AsyncSession, id_proveedor: int) -> Proveedor | None:
    result = await db.execute(
        select(Proveedor).where(Proveedor.id_proveedor == id_proveedor)
    )
    return result.scalar_one_or_none()


async def create_proveedor(db: AsyncSession, proveedor_in: ProveedorCreate) -> Proveedor:
    proveedor = Proveedor(**proveedor_in.model_dump())
    db.add(proveedor)
    await db.flush()
    await db.refresh(proveedor)
    return proveedor


async def update_proveedor(
    db: AsyncSession, proveedor: Proveedor, proveedor_in: ProveedorUpdate
) -> Proveedor:
    update_data = proveedor_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(proveedor, field, value)
    await db.flush()
    await db.refresh(proveedor)
    return proveedor


async def delete_proveedor(db: AsyncSession, proveedor: Proveedor) -> None:
    await db.delete(proveedor)
    await db.flush()
