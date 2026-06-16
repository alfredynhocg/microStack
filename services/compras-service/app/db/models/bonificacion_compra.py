from sqlalchemy import ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class BonificacionCompra(Base):
    __tablename__ = "bonificacion_compras"

    id_bonificacion: Mapped[int] = mapped_column(primary_key=True, index=True)
    id_compra: Mapped[int] = mapped_column(
        ForeignKey("compras.id_compra"), nullable=False, index=True
    )
    id_producto: Mapped[int] = mapped_column(
        ForeignKey("productos.id_producto"), nullable=False, index=True
    )
    cantidad_gratis: Mapped[int] = mapped_column(Integer, nullable=False)

    compra: Mapped["Compra"] = relationship(back_populates="bonificaciones")
