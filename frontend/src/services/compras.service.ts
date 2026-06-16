import type {
  Proveedor, ProveedorCreate, ProveedorUpdate,
  Sucursal, SucursalCreate, SucursalUpdate,
  Producto, ProductoCreate, ProductoUpdate,
  Compra, CompraCreate, CompraUpdateEstado,
} from '@/types/api'
import { comprasApi } from './api'

export const comprasService = {
  // ── Proveedores ────────────────────────────────────────────────────────────
  async getProveedores(): Promise<Proveedor[]> {
    const { data } = await comprasApi.get<Proveedor[]>('/api/v1/proveedores/')
    return data
  },
  async getProveedor(id: number): Promise<Proveedor> {
    const { data } = await comprasApi.get<Proveedor>(`/api/v1/proveedores/${id}`)
    return data
  },
  async createProveedor(payload: ProveedorCreate): Promise<Proveedor> {
    const { data } = await comprasApi.post<Proveedor>('/api/v1/proveedores/', payload)
    return data
  },
  async updateProveedor(id: number, payload: ProveedorUpdate): Promise<Proveedor> {
    const { data } = await comprasApi.patch<Proveedor>(`/api/v1/proveedores/${id}`, payload)
    return data
  },
  async deleteProveedor(id: number): Promise<void> {
    await comprasApi.delete(`/api/v1/proveedores/${id}`)
  },

  // ── Sucursales ─────────────────────────────────────────────────────────────
  async getSucursales(): Promise<Sucursal[]> {
    const { data } = await comprasApi.get<Sucursal[]>('/api/v1/sucursales/')
    return data
  },
  async createSucursal(payload: SucursalCreate): Promise<Sucursal> {
    const { data } = await comprasApi.post<Sucursal>('/api/v1/sucursales/', payload)
    return data
  },
  async updateSucursal(id: number, payload: SucursalUpdate): Promise<Sucursal> {
    const { data } = await comprasApi.patch<Sucursal>(`/api/v1/sucursales/${id}`, payload)
    return data
  },
  async deleteSucursal(id: number): Promise<void> {
    await comprasApi.delete(`/api/v1/sucursales/${id}`)
  },

  // ── Productos ──────────────────────────────────────────────────────────────
  async getProductos(): Promise<Producto[]> {
    const { data } = await comprasApi.get<Producto[]>('/api/v1/productos/')
    return data
  },
  async createProducto(payload: ProductoCreate): Promise<Producto> {
    const { data } = await comprasApi.post<Producto>('/api/v1/productos/', payload)
    return data
  },
  async updateProducto(id: number, payload: ProductoUpdate): Promise<Producto> {
    const { data } = await comprasApi.patch<Producto>(`/api/v1/productos/${id}`, payload)
    return data
  },
  async deleteProducto(id: number): Promise<void> {
    await comprasApi.delete(`/api/v1/productos/${id}`)
  },

  // ── Compras ────────────────────────────────────────────────────────────────
  async getCompras(): Promise<Compra[]> {
    const { data } = await comprasApi.get<Compra[]>('/api/v1/compras/')
    return data
  },
  async getCompra(id: number): Promise<Compra> {
    const { data } = await comprasApi.get<Compra>(`/api/v1/compras/${id}`)
    return data
  },
  async createCompra(payload: CompraCreate): Promise<Compra> {
    const { data } = await comprasApi.post<Compra>('/api/v1/compras/', payload)
    return data
  },
  async updateEstadoCompra(id: number, payload: CompraUpdateEstado): Promise<Compra> {
    const { data } = await comprasApi.patch<Compra>(`/api/v1/compras/${id}/estado`, payload)
    return data
  },
}
