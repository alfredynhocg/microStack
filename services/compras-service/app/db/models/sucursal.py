from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Sucursal(Base):
    __tablename__ = "sucursales"

    id_sucursal: Mapped[int] = mapped_column(primary_key=True, index=True)
    nombre: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    direccion: Mapped[str | None] = mapped_column(String(255), nullable=True)
