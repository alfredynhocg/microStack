from sqlalchemy import ForeignKey, Integer, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class DetalleCompra(Base):
    __tablename__ = "detalle_compras"

    id_detalle_compra: Mapped[int] = mapped_column(primary_key=True, index=True)
    id_compra: Mapped[int] = mapped_column(
        ForeignKey("compras.id_compra"), nullable=False, index=True
    )
    id_producto: Mapped[int] = mapped_column(
        ForeignKey("productos.id_producto"), nullable=False, index=True
    )
    cantidad: Mapped[int] = mapped_column(Integer, nullable=False)
    precio: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    subtotal: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)

    compra: Mapped["Compra"] = relationship(back_populates="detalles")
