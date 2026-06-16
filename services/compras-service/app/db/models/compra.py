from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, DateTime, ForeignKey, Numeric, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.db.models.bonificacion_compra import BonificacionCompra
    from app.db.models.detalle_compra import DetalleCompra


class Compra(Base):
    __tablename__ = "compras"

    id_compra: Mapped[int] = mapped_column(primary_key=True, index=True)
    id_proveedor: Mapped[int] = mapped_column(
        ForeignKey("proveedores.id_proveedor"), nullable=False, index=True
    )
    id_sucursal: Mapped[int] = mapped_column(
        ForeignKey("sucursales.id_sucursal"), nullable=False, index=True
    )
    fecha: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    subtotal: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    descuento: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False, default=0)
    total: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    estado: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    detalles: Mapped[list["DetalleCompra"]] = relationship(
        back_populates="compra", cascade="all, delete-orphan"
    )
    bonificaciones: Mapped[list["BonificacionCompra"]] = relationship(
        back_populates="compra", cascade="all, delete-orphan"
    )
