from datetime import datetime

from pydantic import BaseModel, Field

from app.schemas.bonificacion_compra import BonificacionCompraCreate, BonificacionCompraResponse
from app.schemas.detalle_compra import DetalleCompraCreate, DetalleCompraResponse


class CompraCreate(BaseModel):
    id_proveedor: int
    id_sucursal: int
    descuento: float = Field(default=0, ge=0)
    detalles: list[DetalleCompraCreate] = Field(min_length=1)
    bonificaciones: list[BonificacionCompraCreate] = Field(default_factory=list)


class CompraEstadoUpdate(BaseModel):
    estado: bool


class CompraResponse(BaseModel):
    id_compra: int
    id_proveedor: int
    id_sucursal: int
    fecha: datetime
    subtotal: float
    descuento: float
    total: float
    estado: bool
    detalles: list[DetalleCompraResponse] = []
    bonificaciones: list[BonificacionCompraResponse] = []

    model_config = {"from_attributes": True}
