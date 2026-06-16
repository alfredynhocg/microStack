<template>
  <Vertical>
    <PageTitle subtitle="Compras" title="Compras" />

    <div class="card">
      <div class="card-header">
        <h6 class="card-title">Compras ({{ compras.length }})</h6>
        <button
          class="btn btn-sm bg-primary text-white"
          @click="prepararFormCrear"
        >
          <Icon icon="lucide:plus" class="size-4 me-1" />
          Nueva Compra
        </button>
      </div>

      <div class="flex flex-col">
        <div class="overflow-x-auto">
          <div class="min-w-full inline-block align-middle">
            <div class="overflow-hidden">
              <div v-if="loading" class="flex justify-center items-center py-12">
                <Icon icon="lucide:loader-circle" class="size-8 animate-spin text-primary" />
              </div>
              <div v-else-if="error" class="p-6 text-center text-danger text-sm">{{ error }}</div>
              <table v-else class="min-w-full divide-y divide-default-200">
                <thead class="bg-default-100 font-normal whitespace-nowrap">
                  <tr class="text-sm text-default-800">
                    <th class="px-3.5 py-3 font-medium text-start">ID</th>
                    <th class="px-3.5 py-3 font-medium text-start">Proveedor</th>
                    <th class="px-3.5 py-3 font-medium text-start">Sucursal</th>
                    <th class="px-3.5 py-3 font-medium text-start">Fecha</th>
                    <th class="px-3.5 py-3 font-medium text-start">Subtotal</th>
                    <th class="px-3.5 py-3 font-medium text-start">Descuento</th>
                    <th class="px-3.5 py-3 font-medium text-start">Total</th>
                    <th class="px-3.5 py-3 font-medium text-start">Estado</th>
                    <th class="px-3.5 py-3 font-medium text-start">Acciones</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-default-200">
                  <tr
                    v-for="c in compras"
                    :key="c.id_compra"
                    class="text-default-800 font-normal whitespace-nowrap"
                  >
                    <td class="px-3.5 py-3 text-sm text-primary">#{{ c.id_compra }}</td>
                    <td class="px-3.5 py-3 text-sm font-medium">{{ nombreProveedor(c.id_proveedor) }}</td>
                    <td class="px-3.5 py-3 text-sm">{{ nombreSucursal(c.id_sucursal) }}</td>
                    <td class="px-3.5 py-3 text-sm">{{ formatFecha(c.fecha) }}</td>
                    <td class="px-3.5 py-3 text-sm">{{ formatMoneda(c.subtotal) }}</td>
                    <td class="px-3.5 py-3 text-sm">{{ formatMoneda(c.descuento) }}</td>
                    <td class="px-3.5 py-3 text-sm font-semibold text-success">{{ formatMoneda(c.total) }}</td>
                    <td class="px-3.5 py-3 text-sm">
                      <span
                        :class="c.estado ? 'bg-success/10 text-success' : 'bg-danger/10 text-danger'"
                        class="px-2 py-0.5 rounded text-xs font-medium"
                      >
                        {{ c.estado ? 'Activa' : 'Anulada' }}
                      </span>
                    </td>
                    <td class="px-3.5 py-3">
                      <div class="flex items-center gap-2">
                        <button
                          class="flex size-8 bg-default-200 rounded-md items-center justify-center hover:bg-primary/10 hover:text-primary transition-all text-default-600"
                          @click="verDetalle(c)"
                        >
                          <Icon icon="lucide:eye" class="size-4" />
                        </button>
                        <button
                          v-if="c.estado"
                          class="flex size-8 bg-default-200 rounded-md items-center justify-center hover:bg-danger/10 hover:text-danger transition-all text-default-600"
                          @click="abrirAnular(c)"
                        >
                          <Icon icon="lucide:ban" class="size-4" />
                        </button>
                      </div>
                    </td>
                  </tr>
                  <tr v-if="compras.length === 0">
                    <td colspan="9" class="px-3.5 py-8 text-center text-sm text-default-500">
                      No hay compras registradas.
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Modal Nueva Compra -->
    <div
      id="modalCrearCompra"
      class="hs-overlay hidden size-full fixed top-0 start-0 z-80 overflow-x-hidden overflow-y-auto pointer-events-none"
      role="dialog"
      tabindex="-1"
    >
      <div class="hs-overlay-animation-target hs-overlay-open:scale-100 hs-overlay-open:opacity-100 scale-95 opacity-0 ease-in-out transition-all duration-200 max-w-2xl lg:w-full m-3 mx-auto min-h-[calc(100%-56px)] flex items-center">
        <div class="w-full flex flex-col card border border-default-200 shadow-2xs rounded-xl pointer-events-auto">
          <div class="card-header">
            <h3 class="font-semibold text-base text-default-800">Nueva Compra</h3>
            <button type="button" data-hs-overlay="#modalCrearCompra">
              <Icon icon="lucide:x" class="size-5" />
            </button>
          </div>
          <div class="card-body overflow-y-auto max-h-[70vh]">
            <!-- Datos generales -->
            <div class="grid grid-cols-1 gap-4 lg:grid-cols-3 mb-6">
              <div>
                <label class="block mb-1.5 text-sm font-medium text-default-700">Proveedor *</label>
                <select v-model="formCrear.id_proveedor" class="form-input">
                  <option :value="0" disabled>Seleccionar...</option>
                  <option v-for="p in proveedores" :key="p.id_proveedor" :value="p.id_proveedor">
                    {{ p.razon_social }}
                  </option>
                </select>
              </div>
              <div>
                <label class="block mb-1.5 text-sm font-medium text-default-700">Sucursal *</label>
                <select v-model="formCrear.id_sucursal" class="form-input">
                  <option :value="0" disabled>Seleccionar...</option>
                  <option v-for="s in sucursales" :key="s.id_sucursal" :value="s.id_sucursal">
                    {{ s.nombre }}
                  </option>
                </select>
              </div>
              <div>
                <label class="block mb-1.5 text-sm font-medium text-default-700">Descuento (Bs.)</label>
                <input v-model.number="formCrear.descuento" type="number" min="0" step="0.01" class="form-input" placeholder="0.00" />
              </div>
            </div>

            <!-- Detalle de compra -->
            <div class="mb-6">
              <div class="flex items-center justify-between mb-3">
                <h6 class="text-sm font-semibold text-default-800">Detalle de Compra *</h6>
                <button type="button" class="btn btn-sm bg-default-100 text-default-700 hover:bg-primary/10 hover:text-primary" @click="agregarDetalle">
                  <Icon icon="lucide:plus" class="size-3.5 me-1" />
                  Agregar línea
                </button>
              </div>
              <div class="overflow-x-auto">
                <table class="min-w-full text-sm">
                  <thead>
                    <tr class="text-default-600 border-b border-default-200">
                      <th class="pb-2 text-start font-medium">Producto</th>
                      <th class="pb-2 text-start font-medium w-24">Cantidad</th>
                      <th class="pb-2 text-start font-medium w-28">Precio (Bs.)</th>
                      <th class="pb-2 text-start font-medium w-28">Subtotal</th>
                      <th class="pb-2 w-10"></th>
                    </tr>
                  </thead>
                  <tbody class="divide-y divide-default-100">
                    <tr v-for="(d, i) in formCrear.detalles" :key="i">
                      <td class="py-2 pe-2">
                        <select v-model="d.id_producto" class="form-input text-sm">
                          <option :value="0" disabled>Seleccionar...</option>
                          <option v-for="p in productos" :key="p.id_producto" :value="p.id_producto">{{ p.nombre }}</option>
                        </select>
                      </td>
                      <td class="py-2 pe-2">
                        <input v-model.number="d.cantidad" type="number" min="1" class="form-input text-sm" />
                      </td>
                      <td class="py-2 pe-2">
                        <input v-model.number="d.precio" type="number" min="0.01" step="0.01" class="form-input text-sm" placeholder="0.00" />
                      </td>
                      <td class="py-2 pe-2 text-default-600">
                        {{ formatMoneda(d.cantidad * d.precio) }}
                      </td>
                      <td class="py-2">
                        <button type="button" class="flex size-7 rounded items-center justify-center hover:bg-danger/10 hover:text-danger text-default-500 transition-all" @click="quitarDetalle(i)">
                          <Icon icon="lucide:x" class="size-3.5" />
                        </button>
                      </td>
                    </tr>
                    <tr v-if="formCrear.detalles.length === 0">
                      <td colspan="5" class="py-4 text-center text-default-400 text-xs">Agrega al menos un producto.</td>
                    </tr>
                  </tbody>
                  <tfoot class="border-t border-default-200">
                    <tr>
                      <td colspan="3" class="pt-2 text-sm font-medium text-default-700 text-end pe-2">Subtotal:</td>
                      <td class="pt-2 text-sm font-semibold">{{ formatMoneda(subtotalCalculado) }}</td>
                      <td></td>
                    </tr>
                    <tr>
                      <td colspan="3" class="pt-1 text-sm font-medium text-default-700 text-end pe-2">Descuento:</td>
                      <td class="pt-1 text-sm text-danger">- {{ formatMoneda(formCrear.descuento) }}</td>
                      <td></td>
                    </tr>
                    <tr>
                      <td colspan="3" class="pt-1 text-sm font-semibold text-default-800 text-end pe-2">Total:</td>
                      <td class="pt-1 text-sm font-bold text-success">{{ formatMoneda(totalCalculado) }}</td>
                      <td></td>
                    </tr>
                  </tfoot>
                </table>
              </div>
            </div>

            <!-- Bonificaciones -->
            <div>
              <div class="flex items-center justify-between mb-3">
                <h6 class="text-sm font-semibold text-default-800">Bonificaciones <span class="text-default-400 font-normal">(opcional)</span></h6>
                <button type="button" class="btn btn-sm bg-default-100 text-default-700 hover:bg-primary/10 hover:text-primary" @click="agregarBonificacion">
                  <Icon icon="lucide:plus" class="size-3.5 me-1" />
                  Agregar
                </button>
              </div>
              <div class="overflow-x-auto" v-if="formCrear.bonificaciones.length > 0">
                <table class="min-w-full text-sm">
                  <thead>
                    <tr class="text-default-600 border-b border-default-200">
                      <th class="pb-2 text-start font-medium">Producto</th>
                      <th class="pb-2 text-start font-medium w-28">Cantidad Gratis</th>
                      <th class="pb-2 w-10"></th>
                    </tr>
                  </thead>
                  <tbody class="divide-y divide-default-100">
                    <tr v-for="(b, i) in formCrear.bonificaciones" :key="i">
                      <td class="py-2 pe-2">
                        <select v-model="b.id_producto" class="form-input text-sm">
                          <option :value="0" disabled>Seleccionar...</option>
                          <option v-for="p in productos" :key="p.id_producto" :value="p.id_producto">{{ p.nombre }}</option>
                        </select>
                      </td>
                      <td class="py-2 pe-2">
                        <input v-model.number="b.cantidad_gratis" type="number" min="1" class="form-input text-sm" />
                      </td>
                      <td class="py-2">
                        <button type="button" class="flex size-7 rounded items-center justify-center hover:bg-danger/10 hover:text-danger text-default-500 transition-all" @click="quitarBonificacion(i)">
                          <Icon icon="lucide:x" class="size-3.5" />
                        </button>
                      </td>
                    </tr>
                  </tbody>
                </table>
              </div>
            </div>

            <p v-if="errorModal" class="mt-4 text-sm text-danger">{{ errorModal }}</p>
          </div>
          <div class="card-footer flex justify-end gap-2">
            <button type="button" class="btn bg-transparent border-0 text-danger hover:bg-danger/10" data-hs-overlay="#modalCrearCompra">Cancelar</button>
            <button type="button" class="btn bg-primary text-white" :disabled="guardando" @click="crear">
              <Icon v-if="guardando" icon="lucide:loader-circle" class="size-4 me-1 animate-spin" />
              Registrar Compra
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Modal Detalle -->
    <div
      id="modalDetalleCompra"
      class="hs-overlay hidden size-full fixed top-0 start-0 z-80 overflow-x-hidden overflow-y-auto pointer-events-none"
      role="dialog"
      tabindex="-1"
    >
      <div class="hs-overlay-animation-target hs-overlay-open:scale-100 hs-overlay-open:opacity-100 scale-95 opacity-0 ease-in-out transition-all duration-200 max-w-2xl lg:w-full m-3 mx-auto min-h-[calc(100%-56px)] flex items-center">
        <div class="w-full flex flex-col card border border-default-200 shadow-2xs rounded-xl pointer-events-auto" v-if="compraDetalle">
          <div class="card-header">
            <h3 class="font-semibold text-base text-default-800">Compra #{{ compraDetalle.id_compra }}</h3>
            <button type="button" data-hs-overlay="#modalDetalleCompra">
              <Icon icon="lucide:x" class="size-5" />
            </button>
          </div>
          <div class="card-body overflow-y-auto max-h-[65vh]">
            <!-- Info general -->
            <div class="grid grid-cols-2 lg:grid-cols-4 gap-4 mb-6">
              <div>
                <p class="text-xs text-default-500 mb-0.5">Proveedor</p>
                <p class="text-sm font-medium text-default-800">{{ nombreProveedor(compraDetalle.id_proveedor) }}</p>
              </div>
              <div>
                <p class="text-xs text-default-500 mb-0.5">Sucursal</p>
                <p class="text-sm font-medium text-default-800">{{ nombreSucursal(compraDetalle.id_sucursal) }}</p>
              </div>
              <div>
                <p class="text-xs text-default-500 mb-0.5">Fecha</p>
                <p class="text-sm font-medium text-default-800">{{ formatFecha(compraDetalle.fecha) }}</p>
              </div>
              <div>
                <p class="text-xs text-default-500 mb-0.5">Estado</p>
                <span
                  :class="compraDetalle.estado ? 'bg-success/10 text-success' : 'bg-danger/10 text-danger'"
                  class="px-2 py-0.5 rounded text-xs font-medium"
                >
                  {{ compraDetalle.estado ? 'Activa' : 'Anulada' }}
                </span>
              </div>
            </div>

            <!-- Detalles -->
            <h6 class="text-sm font-semibold text-default-800 mb-2">Productos comprados</h6>
            <table class="min-w-full text-sm mb-6">
              <thead>
                <tr class="text-default-600 border-b border-default-200">
                  <th class="pb-2 text-start font-medium">Producto</th>
                  <th class="pb-2 text-start font-medium">Cantidad</th>
                  <th class="pb-2 text-start font-medium">Precio</th>
                  <th class="pb-2 text-start font-medium">Subtotal</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-default-100">
                <tr v-for="d in compraDetalle.detalles" :key="d.id_detalle_compra">
                  <td class="py-2">{{ nombreProducto(d.id_producto) }}</td>
                  <td class="py-2">{{ d.cantidad }}</td>
                  <td class="py-2">{{ formatMoneda(d.precio) }}</td>
                  <td class="py-2 font-medium">{{ formatMoneda(d.subtotal) }}</td>
                </tr>
              </tbody>
              <tfoot class="border-t border-default-200">
                <tr>
                  <td colspan="3" class="pt-2 text-end text-sm font-medium pe-2">Subtotal:</td>
                  <td class="pt-2 text-sm font-semibold">{{ formatMoneda(compraDetalle.subtotal) }}</td>
                </tr>
                <tr>
                  <td colspan="3" class="pt-1 text-end text-sm font-medium pe-2">Descuento:</td>
                  <td class="pt-1 text-sm text-danger">- {{ formatMoneda(compraDetalle.descuento) }}</td>
                </tr>
                <tr>
                  <td colspan="3" class="pt-1 text-end text-sm font-bold pe-2">Total:</td>
                  <td class="pt-1 text-sm font-bold text-success">{{ formatMoneda(compraDetalle.total) }}</td>
                </tr>
              </tfoot>
            </table>

            <!-- Bonificaciones -->
            <div v-if="compraDetalle.bonificaciones.length > 0">
              <h6 class="text-sm font-semibold text-default-800 mb-2">Bonificaciones</h6>
              <table class="min-w-full text-sm">
                <thead>
                  <tr class="text-default-600 border-b border-default-200">
                    <th class="pb-2 text-start font-medium">Producto</th>
                    <th class="pb-2 text-start font-medium">Cantidad Gratis</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-default-100">
                  <tr v-for="b in compraDetalle.bonificaciones" :key="b.id_bonificacion">
                    <td class="py-2">{{ nombreProducto(b.id_producto) }}</td>
                    <td class="py-2 font-medium text-success">+{{ b.cantidad_gratis }}</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
          <div class="card-footer flex justify-end">
            <button type="button" class="btn bg-default-100 text-default-700" data-hs-overlay="#modalDetalleCompra">Cerrar</button>
          </div>
        </div>
      </div>
    </div>

    <!-- Modal Anular -->
    <div
      id="modalAnularCompra"
      class="hs-overlay hidden size-full fixed top-0 start-0 z-80 overflow-x-hidden overflow-y-auto pointer-events-none"
      role="dialog"
      tabindex="-1"
    >
      <div class="hs-overlay-animation-target hs-overlay-open:scale-100 hs-overlay-open:opacity-100 scale-95 opacity-0 ease-in-out transition-all duration-200 md:w-sm m-3 mx-auto min-h-[calc(100%-56px)] flex items-center">
        <div class="w-full flex flex-col card shadow-2xs border border-default-200 rounded-xl pointer-events-auto px-6 py-8 relative">
          <div class="absolute top-3 end-3">
            <button type="button" data-hs-overlay="#modalAnularCompra">
              <Icon icon="lucide:x" class="size-5" />
            </button>
          </div>
          <div class="text-center">
            <div class="flex justify-center mb-4">
              <div class="flex size-12 bg-warning/10 rounded-full items-center justify-center">
                <Icon icon="lucide:ban" class="size-6 text-warning" />
              </div>
            </div>
            <h5 class="mb-1 text-lg font-semibold text-default-800">¿Anular compra?</h5>
            <p class="text-default-500 text-sm">
              Se anulará la compra <strong>#{{ seleccionadaAnular?.id_compra }}</strong>. El estado cambiará a inactivo.
            </p>
            <p v-if="errorModal" class="mt-2 text-sm text-danger">{{ errorModal }}</p>
            <div class="mt-5 flex gap-2 justify-center">
              <button class="btn text-default-600 bg-transparent hover:bg-default-100" data-hs-overlay="#modalAnularCompra">Cancelar</button>
              <button class="btn bg-warning text-white" :disabled="guardando" @click="anular">
                <Icon v-if="guardando" icon="lucide:loader-circle" class="size-4 me-1 animate-spin" />
                Sí, anular
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </Vertical>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, nextTick } from 'vue'
import { Icon } from '@iconify/vue'
import PageTitle from '@/components/PageTitle.vue'
import Vertical from '@/layouts/vertical.vue'
import { comprasService } from '@/services/compras.service'
import type {
  Compra, CompraCreate,
  Proveedor, Sucursal, Producto,
  DetalleCompraCreate, BonificacionCompraCreate,
} from '@/types/api'

const compras = ref<Compra[]>([])
const proveedores = ref<Proveedor[]>([])
const sucursales = ref<Sucursal[]>([])
const productos = ref<Producto[]>([])

const loading = ref(false)
const error = ref<string | null>(null)
const guardando = ref(false)
const errorModal = ref<string | null>(null)

const compraDetalle = ref<Compra | null>(null)
const seleccionadaAnular = ref<Compra | null>(null)

const formCrear = ref<CompraCreate>({
  id_proveedor: 0,
  id_sucursal: 0,
  descuento: 0,
  detalles: [],
  bonificaciones: [],
})

const subtotalCalculado = computed(() =>
  formCrear.value.detalles.reduce((sum, d) => sum + d.cantidad * d.precio, 0)
)
const totalCalculado = computed(() =>
  Math.max(0, subtotalCalculado.value - formCrear.value.descuento)
)

function formatMoneda(v: number) {
  return `Bs. ${Number(v).toFixed(2)}`
}

function formatFecha(iso: string) {
  return new Date(iso).toLocaleDateString('es-BO', { day: '2-digit', month: 'short', year: 'numeric' })
}

function nombreProveedor(id: number) {
  return proveedores.value.find(p => p.id_proveedor === id)?.razon_social ?? `#${id}`
}
function nombreSucursal(id: number) {
  return sucursales.value.find(s => s.id_sucursal === id)?.nombre ?? `#${id}`
}
function nombreProducto(id: number) {
  return productos.value.find(p => p.id_producto === id)?.nombre ?? `#${id}`
}

async function cargar() {
  loading.value = true
  error.value = null
  try {
    const [c, p, s, pr] = await Promise.all([
      comprasService.getCompras(),
      comprasService.getProveedores(),
      comprasService.getSucursales(),
      comprasService.getProductos(),
    ])
    compras.value = c
    proveedores.value = p
    sucursales.value = s
    productos.value = pr
  } catch {
    error.value = 'Error al cargar datos.'
  } finally {
    loading.value = false
  }
}

function prepararFormCrear() {
  formCrear.value = { id_proveedor: 0, id_sucursal: 0, descuento: 0, detalles: [], bonificaciones: [] }
  errorModal.value = null
  agregarDetalle()
  nextTick(() => window.HSOverlay?.open('#modalCrearCompra'))
}

function agregarDetalle() {
  formCrear.value.detalles.push({ id_producto: 0, cantidad: 1, precio: 0 })
}

function quitarDetalle(i: number) {
  formCrear.value.detalles.splice(i, 1)
}

function agregarBonificacion() {
  formCrear.value.bonificaciones.push({ id_producto: 0, cantidad_gratis: 1 } as BonificacionCompraCreate)
}

function quitarBonificacion(i: number) {
  formCrear.value.bonificaciones.splice(i, 1)
}

function verDetalle(c: Compra) {
  compraDetalle.value = c
  nextTick(() => window.HSOverlay?.open('#modalDetalleCompra'))
}

function abrirAnular(c: Compra) {
  seleccionadaAnular.value = c
  errorModal.value = null
  nextTick(() => window.HSOverlay?.open('#modalAnularCompra'))
}

async function crear() {
  if (!formCrear.value.id_proveedor || !formCrear.value.id_sucursal) {
    errorModal.value = 'Selecciona proveedor y sucursal.'
    return
  }
  if (formCrear.value.detalles.length === 0) {
    errorModal.value = 'Agrega al menos un producto al detalle.'
    return
  }
  const detalleInvalido = formCrear.value.detalles.some(d => !d.id_producto || d.cantidad < 1 || d.precio <= 0)
  if (detalleInvalido) {
    errorModal.value = 'Verifica que todos los productos tengan cantidad ≥ 1 y precio > 0.'
    return
  }
  guardando.value = true
  errorModal.value = null
  try {
    await comprasService.createCompra(formCrear.value)
    await cargar()
    await nextTick()
    window.HSOverlay?.close('#modalCrearCompra')
  } catch (e: any) {
    errorModal.value = e?.response?.data?.detail ?? 'Error al registrar la compra.'
  } finally {
    guardando.value = false
  }
}

async function anular() {
  if (!seleccionadaAnular.value) return
  guardando.value = true
  errorModal.value = null
  try {
    await comprasService.updateEstadoCompra(seleccionadaAnular.value.id_compra, { estado: false })
    await cargar()
    await nextTick()
    window.HSOverlay?.close('#modalAnularCompra')
  } catch (e: any) {
    errorModal.value = e?.response?.data?.detail ?? 'Error al anular la compra.'
  } finally {
    guardando.value = false
  }
}

onMounted(cargar)
</script>
