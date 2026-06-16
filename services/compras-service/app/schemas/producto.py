from pydantic import BaseModel, Field


class ProductoCreate(BaseModel):
    nombre: str = Field(min_length=1, max_length=255)
    descripcion: str | None = None


class ProductoUpdate(BaseModel):
    nombre: str | None = Field(default=None, min_length=1, max_length=255)
    descripcion: str | None = None


class ProductoResponse(BaseModel):
    id_producto: int
    nombre: str
    descripcion: str | None

    model_config = {"from_attributes": True}
