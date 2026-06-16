from sqlalchemy import Boolean, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Proveedor(Base):
    __tablename__ = "proveedores"

    id_proveedor: Mapped[int] = mapped_column(primary_key=True, index=True)
    razon_social: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    nit: Mapped[str] = mapped_column(String(50), nullable=False, unique=True, index=True)
    telefono: Mapped[str | None] = mapped_column(String(50), nullable=True)
    correo: Mapped[str | None] = mapped_column(String(255), nullable=True)
    direccion: Mapped[str | None] = mapped_column(String(255), nullable=True)
    estado: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
