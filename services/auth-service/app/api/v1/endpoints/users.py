from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_current_user
from app.crud.user import create_user, get_user_by_email
from app.db.models.user import User
from app.db.session import get_db
from app.schemas.user import UserCreate, UserResponse

router = APIRouter(prefix="/users", tags=["Usuarios"])


@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Registrar usuario",
)
async def register_user(user_in: UserCreate, db: AsyncSession = Depends(get_db)):
    existing = await get_user_by_email(db, user_in.email)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Ya existe un usuario con ese email",
        )
    return await create_user(db, user_in)


@router.get(
    "/me",
    response_model=UserResponse,
    summary="Mi perfil",
    description="Retorna los datos del usuario autenticado (requiere JWT).",
)
async def get_me(current_user: User = Depends(get_current_user)):
    return current_user
