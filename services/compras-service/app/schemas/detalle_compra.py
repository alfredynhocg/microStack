from pydantic import BaseModel, Field


class DetalleCompraCreate(BaseModel):
    id_producto: int
    cantidad: int = Field(gt=0)
    precio: float = Field(gt=0)


class DetalleCompraResponse(BaseModel):
    id_detalle_compra: int
    id_compra: int
    id_producto: int
    cantidad: int
    precio: float
    subtotal: float

    model_config = {"from_attributes": True}
