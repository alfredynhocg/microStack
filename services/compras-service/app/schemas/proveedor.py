from pydantic import BaseModel, Field


class ProveedorCreate(BaseModel):
    razon_social: str = Field(min_length=1, max_length=255)
    nit: str = Field(min_length=1, max_length=50)
    telefono: str | None = None
    correo: str | None = None
    direccion: str | None = None


class ProveedorUpdate(BaseModel):
    razon_social: str | None = Field(default=None, min_length=1, max_length=255)
    nit: str | None = Field(default=None, min_length=1, max_length=50)
    telefono: str | None = None
    correo: str | None = None
    direccion: str | None = None
    estado: bool | None = None


class ProveedorResponse(BaseModel):
    id_proveedor: int
    razon_social: str
    nit: str
    telefono: str | None
    correo: str | None
    direccion: str | None
    estado: bool

    model_config = {"from_attributes": True}
