from pydantic import BaseModel, Field


class SucursalCreate(BaseModel):
    nombre: str = Field(min_length=1, max_length=255)
    direccion: str | None = None


class SucursalUpdate(BaseModel):
    nombre: str | None = Field(default=None, min_length=1, max_length=255)
    direccion: str | None = None


class SucursalResponse(BaseModel):
    id_sucursal: int
    nombre: str
    direccion: str | None

    model_config = {"from_attributes": True}
