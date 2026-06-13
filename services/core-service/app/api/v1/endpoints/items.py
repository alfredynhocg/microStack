from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_current_user_info
from app.crud.item import create_item, delete_item, get_item, get_items_by_owner, update_item
from app.db.session import get_db
from app.schemas.item import ItemCreate, ItemResponse, ItemUpdate

router = APIRouter(prefix="/items", tags=["Items"])


@router.get("/", response_model=list[ItemResponse], summary="Listar mis items")
async def list_items(
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    return await get_items_by_owner(db, owner_id=current_user["id"])


@router.post(
    "/",
    response_model=ItemResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Crear item",
)
async def create(
    item_in: ItemCreate,
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    return await create_item(db, item_in, owner_id=current_user["id"])


@router.get("/{item_id}", response_model=ItemResponse, summary="Obtener item por ID")
async def get_one(
    item_id: int,
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    item = await get_item(db, item_id, owner_id=current_user["id"])
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item no encontrado")
    return item


@router.patch("/{item_id}", response_model=ItemResponse, summary="Actualizar item")
async def update(
    item_id: int,
    item_in: ItemUpdate,
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    item = await get_item(db, item_id, owner_id=current_user["id"])
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item no encontrado")
    return await update_item(db, item, item_in)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Eliminar item")
async def remove(
    item_id: int,
    current_user: dict = Depends(get_current_user_info),
    db: AsyncSession = Depends(get_db),
):
    item = await get_item(db, item_id, owner_id=current_user["id"])
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item no encontrado")
    await delete_item(db, item)
