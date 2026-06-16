import type { MenuItemType } from '@/types/layout'

export const menuItems: MenuItemType[] = [
  {
    key: 'overview-title',
    label: 'General',
    isTitle: true
  },
  {
    key: 'dashboard',
    label: 'Dashboard',
    icon: 'lucide:monitor-dot',
    url: '/dashboard/ecommerce'
  },
  {
    key: 'compras-title',
    label: 'Gestión de Compras',
    isTitle: true
  },
  {
    key: 'compras',
    label: 'Compras',
    icon: 'lucide:shopping-cart',
    children: [
      { key: 'compras-list', label: 'Compras', url: '/compras/compras' },
      { key: 'proveedores', label: 'Proveedores', url: '/compras/proveedores' },
      { key: 'sucursales', label: 'Sucursales', url: '/compras/sucursales' },
      { key: 'productos-compras', label: 'Productos', url: '/compras/productos' }
    ]
  }
]
