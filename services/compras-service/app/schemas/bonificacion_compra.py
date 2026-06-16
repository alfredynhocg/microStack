from pydantic import BaseModel, Field


class BonificacionCompraCreate(BaseModel):
    id_producto: int
    cantidad_gratis: int = Field(gt=0)


class BonificacionCompraResponse(BaseModel):
    id_bonificacion: int
    id_compra: int
    id_producto: int
    cantidad_gratis: int

    model_config = {"from_attributes": True}
