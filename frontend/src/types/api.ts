export interface User {
  id: number
  email: string
  full_name: string | null
  is_active: boolean
  is_superuser: boolean
  created_at: string
}

export interface UserCreate {
  email: string
  password: string
  full_name?: string
}

export interface Token {
  access_token: string
  token_type: string
}

export interface Item {
  id: number
  title: string
  description: string | null
  owner_id: number
  created_at: string
  updated_at: string
}

export interface ItemCreate {
  title: string
  description?: string
}

export interface ItemUpdate {
  title?: string
  description?: string
}

// ── Compras ───────────────────────────────────────────────────────────────────

export interface Proveedor {
  id_proveedor: number
  razon_social: string
  nit: string
  telefono: string | null
  correo: string | null
  direccion: string | null
  estado: boolean
}

export interface ProveedorCreate {
  razon_social: string
  nit: string
  telefono?: string
  correo?: string
  direccion?: string
}

export interface ProveedorUpdate {
  razon_social?: string
  nit?: string
  telefono?: string
  correo?: string
  direccion?: string
  estado?: boolean
}

export interface Sucursal {
  id_sucursal: number
  nombre: string
  direccion: string | null
}

export interface SucursalCreate {
  nombre: string
  direccion?: string
}

export interface SucursalUpdate {
  nombre?: string
  direccion?: string
}

export interface Producto {
  id_producto: number
  nombre: string
  descripcion: string | null
}

export interface ProductoCreate {
  nombre: string
  descripcion?: string
}

export interface ProductoUpdate {
  nombre?: string
  descripcion?: string
}

export interface DetalleCompraCreate {
  id_producto: number
  cantidad: number
  precio: number
}

export interface DetalleCompraResponse {
  id_detalle_compra: number
  id_compra: number
  id_producto: number
  cantidad: number
  precio: number
  subtotal: number
}

export interface BonificacionCompraCreate {
  id_producto: number
  cantidad_gratis: number
}

export interface BonificacionCompraResponse {
  id_bonificacion: number
  id_compra: number
  id_producto: number
  cantidad_gratis: number
}

export interface Compra {
  id_compra: number
  id_proveedor: number
  id_sucursal: number
  fecha: string
  subtotal: number
  descuento: number
  total: number
  estado: boolean
  detalles: DetalleCompraResponse[]
  bonificaciones: BonificacionCompraResponse[]
}

export interface CompraCreate {
  id_proveedor: number
  id_sucursal: number
  descuento: number
  detalles: DetalleCompraCreate[]
  bonificaciones: BonificacionCompraCreate[]
}

export interface CompraUpdateEstado {
  estado: boolean
}
