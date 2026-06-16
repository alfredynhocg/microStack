"""
Seed inicial para compras-service.
Ejecutar con:  python -m app.seeds
"""
import asyncio

from sqlalchemy import text

from app.db import models  # noqa: F401  — registra modelos antes de create_all
from app.db.base import Base
from app.db.models.bonificacion_compra import BonificacionCompra
from app.db.models.compra import Compra
from app.db.models.detalle_compra import DetalleCompra
from app.db.models.producto import Producto
from app.db.models.proveedor import Proveedor
from app.db.models.sucursal import Sucursal
from app.db.session import AsyncSessionLocal, engine


async def seed():
    # Asegura que las tablas existen
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with AsyncSessionLocal() as db:
        # Evita duplicar seeds si ya hay datos
        result = await db.execute(text("SELECT COUNT(*) FROM proveedores"))
        if result.scalar_one() > 0:
            print("⚠  La base ya tiene datos. Seeds omitidos.")
            return

        # ── Proveedores ───────────────────────────────────────────────────────
        proveedores = [
            Proveedor(razon_social="Distribuidora El Palmar S.A.", nit="1023456789", telefono="77701010", correo="palmar@correo.com", direccion="Av. Blanco Galindo Km 5", estado=True),
            Proveedor(razon_social="Importaciones Andinas Ltda.", nit="2034567890", telefono="77802020", correo="andinas@correo.com", direccion="Calle Potosí #123", estado=True),
            Proveedor(razon_social="Comercial La Paz S.R.L.", nit="3045678901", telefono="77903030", correo="lapaz@correo.com", direccion="Av. América #456", estado=True),
            Proveedor(razon_social="Agro Bolivia S.A.", nit="4056789012", telefono="77604040", correo="agro@correo.com", direccion="Zona Sur, Calle 21", estado=False),
        ]
        db.add_all(proveedores)
        await db.flush()

        # ── Sucursales ────────────────────────────────────────────────────────
        sucursales = [
            Sucursal(nombre="Sucursal Central", direccion="Av. Heroínas #101, Cochabamba"),
            Sucursal(nombre="Sucursal Norte", direccion="Av. América #789, Cochabamba"),
            Sucursal(nombre="Sucursal Sur", direccion="Av. Petrolera Km 3, Cochabamba"),
        ]
        db.add_all(sucursales)
        await db.flush()

        # ── Productos ─────────────────────────────────────────────────────────
        productos = [
            Producto(nombre="Arroz Bolivi Extra 5kg", descripcion="Arroz de grano largo, bolsa de 5kg"),
            Producto(nombre="Aceite Fino 1L", descripcion="Aceite vegetal refinado, botella de 1 litro"),
            Producto(nombre="Azúcar Blanca 1kg", descripcion="Azúcar refinada, bolsa de 1kg"),
            Producto(nombre="Harina de Trigo 50kg", descripcion="Harina especial para panificación, saco 50kg"),
            Producto(nombre="Sal Yodada 1kg", descripcion="Sal de mesa yodada, bolsa de 1kg"),
            Producto(nombre="Fideo Tallarin 500g", descripcion="Fideos de trigo, paquete de 500g"),
        ]
        db.add_all(productos)
        await db.flush()

        # ── Compras ───────────────────────────────────────────────────────────
        # Compra 1: Distribuidora El Palmar → Sucursal Central
        det1 = [
            DetalleCompra(id_producto=productos[0].id_producto, cantidad=100, precio=8.50, subtotal=850.00),
            DetalleCompra(id_producto=productos[1].id_producto, cantidad=50,  precio=12.00, subtotal=600.00),
            DetalleCompra(id_producto=productos[2].id_producto, cantidad=200, precio=4.50, subtotal=900.00),
        ]
        bon1 = [
            BonificacionCompra(id_producto=productos[0].id_producto, cantidad_gratis=10),
        ]
        subtotal1 = sum(d.subtotal for d in det1)
        descuento1 = 100.0
        compra1 = Compra(
            id_proveedor=proveedores[0].id_proveedor,
            id_sucursal=sucursales[0].id_sucursal,
            subtotal=subtotal1,
            descuento=descuento1,
            total=subtotal1 - descuento1,
            estado=True,
            detalles=det1,
            bonificaciones=bon1,
        )
        db.add(compra1)

        # Compra 2: Importaciones Andinas → Sucursal Norte
        det2 = [
            DetalleCompra(id_producto=productos[3].id_producto, cantidad=20, precio=180.00, subtotal=3600.00),
            DetalleCompra(id_producto=productos[4].id_producto, cantidad=300, precio=2.50, subtotal=750.00),
        ]
        bon2 = [
            BonificacionCompra(id_producto=productos[4].id_producto, cantidad_gratis=30),
            BonificacionCompra(id_producto=productos[3].id_producto, cantidad_gratis=2),
        ]
        subtotal2 = sum(d.subtotal for d in det2)
        descuento2 = 200.0
        compra2 = Compra(
            id_proveedor=proveedores[1].id_proveedor,
            id_sucursal=sucursales[1].id_sucursal,
            subtotal=subtotal2,
            descuento=descuento2,
            total=subtotal2 - descuento2,
            estado=True,
            detalles=det2,
            bonificaciones=bon2,
        )
        db.add(compra2)

        # Compra 3: Comercial La Paz → Sucursal Sur (anulada)
        det3 = [
            DetalleCompra(id_producto=productos[5].id_producto, cantidad=500, precio=5.00, subtotal=2500.00),
        ]
        subtotal3 = sum(d.subtotal for d in det3)
        compra3 = Compra(
            id_proveedor=proveedores[2].id_proveedor,
            id_sucursal=sucursales[2].id_sucursal,
            subtotal=subtotal3,
            descuento=0,
            total=subtotal3,
            estado=False,
            detalles=det3,
            bonificaciones=[],
        )
        db.add(compra3)

        await db.commit()
        print("✅ Seeds cargados correctamente:")
        print(f"   {len(proveedores)} proveedores")
        print(f"   {len(sucursales)} sucursales")
        print(f"   {len(productos)} productos")
        print("   3 compras (2 activas, 1 anulada)")


if __name__ == "__main__":
    asyncio.run(seed())
