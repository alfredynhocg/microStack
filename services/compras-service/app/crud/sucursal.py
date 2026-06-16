from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.sucursal import Sucursal
from app.schemas.sucursal import SucursalCreate, SucursalUpdate


async def get_sucursales(db: AsyncSession) -> list[Sucursal]:
    result = await db.execute(select(Sucursal))
    return list(result.scalars().all())


async def get_sucursal(db: AsyncSession, id_sucursal: int) -> Sucursal | None:
    result = await db.execute(select(Sucursal).where(Sucursal.id_sucursal == id_sucursal))
    return result.scalar_one_or_none()


async def create_sucursal(db: AsyncSession, sucursal_in: SucursalCreate) -> Sucursal:
    sucursal = Sucursal(**sucursal_in.model_dump())
    db.add(sucursal)
    await db.flush()
    await db.refresh(sucursal)
    return sucursal


async def update_sucursal(
    db: AsyncSession, sucursal: Sucursal, sucursal_in: SucursalUpdate
) -> Sucursal:
    update_data = sucursal_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(sucursal, field, value)
    await db.flush()
    await db.refresh(sucursal)
    return sucursal


async def delete_sucursal(db: AsyncSession, sucursal: Sucursal) -> None:
    await db.delete(sucursal)
    await db.flush()
