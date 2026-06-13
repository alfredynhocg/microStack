from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.item import Item
from app.schemas.item import ItemCreate, ItemUpdate


async def get_items_by_owner(db: AsyncSession, owner_id: int) -> list[Item]:
    result = await db.execute(select(Item).where(Item.owner_id == owner_id))
    return list(result.scalars().all())


async def get_item(db: AsyncSession, item_id: int, owner_id: int) -> Item | None:
    result = await db.execute(
        select(Item).where(Item.id == item_id, Item.owner_id == owner_id)
    )
    return result.scalar_one_or_none()


async def create_item(db: AsyncSession, item_in: ItemCreate, owner_id: int) -> Item:
    item = Item(**item_in.model_dump(), owner_id=owner_id)
    db.add(item)
    await db.flush()
    await db.refresh(item)
    return item


async def update_item(db: AsyncSession, item: Item, item_in: ItemUpdate) -> Item:
    update_data = item_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(item, field, value)
    await db.flush()
    await db.refresh(item)
    return item


async def delete_item(db: AsyncSession, item: Item) -> None:
    await db.delete(item)
    await db.flush()
