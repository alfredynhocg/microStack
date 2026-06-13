from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import create_access_token
from app.crud.user import authenticate_user
from app.db.session import get_db
from app.schemas.user import Token

router = APIRouter(prefix="/auth", tags=["Autenticación"])


@router.post(
    "/token",
    response_model=Token,
    summary="Iniciar sesión",
    description="Recibe email y contraseña, retorna un JWT de acceso.",
)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db),
):
    user = await authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email o contraseña incorrectos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Usuario inactivo",
        )
    access_token = create_access_token(subject=user.id)
    return Token(access_token=access_token)
