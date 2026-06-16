from fastapi import APIRouter

from app.api.v1.endpoints.compras import router as compras_router
from app.api.v1.endpoints.productos import router as productos_router
from app.api.v1.endpoints.proveedores import router as proveedores_router
from app.api.v1.endpoints.sucursales import router as sucursales_router

api_router = APIRouter()
api_router.include_router(proveedores_router)
api_router.include_router(sucursales_router)
api_router.include_router(productos_router)
api_router.include_router(compras_router)
