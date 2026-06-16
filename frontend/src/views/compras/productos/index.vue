<template>
  <Vertical>
    <PageTitle subtitle="Compras" title="Productos" />

    <div class="card">
      <div class="card-header">
        <h6 class="card-title">Productos ({{ productos.length }})</h6>
        <button
          class="btn btn-sm bg-primary text-white"
          data-hs-overlay="#modalCrearProducto"
          aria-haspopup="dialog"
        >
          <Icon icon="lucide:plus" class="size-4 me-1" />
          Nuevo Producto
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
                    <th class="px-3.5 py-3 font-medium text-start">Nombre</th>
                    <th class="px-3.5 py-3 font-medium text-start">Descripción</th>
                    <th class="px-3.5 py-3 font-medium text-start">Acciones</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-default-200">
                  <tr
                    v-for="p in productos"
                    :key="p.id_producto"
                    class="text-default-800 font-normal whitespace-nowrap"
                  >
                    <td class="px-3.5 py-3 text-sm text-primary">#{{ p.id_producto }}</td>
                    <td class="px-3.5 py-3 text-sm font-medium">{{ p.nombre }}</td>
                    <td class="px-3.5 py-3 text-sm">{{ p.descripcion ?? '—' }}</td>
                    <td class="px-3.5 py-3">
                      <div class="flex items-center gap-2">
                        <button
                          class="flex size-8 bg-default-200 rounded-md items-center justify-center hover:bg-primary/10 hover:text-primary transition-all text-default-600"
                          @click="abrirEditar(p)"
                        >
                          <Icon icon="lucide:pencil" class="size-4" />
                        </button>
                        <button
                          class="flex size-8 bg-default-200 rounded-md items-center justify-center hover:bg-danger/10 hover:text-danger transition-all text-default-600"
                          @click="abrirEliminar(p)"
                        >
                          <Icon icon="lucide:trash-2" class="size-4" />
                        </button>
                      </div>
                    </td>
                  </tr>
                  <tr v-if="productos.length === 0">
                    <td colspan="4" class="px-3.5 py-8 text-center text-sm text-default-500">
                      No hay productos registrados.
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Modal Crear -->
    <div
      id="modalCrearProducto"
      class="hs-overlay hidden size-full fixed top-0 start-0 z-80 overflow-x-hidden overflow-y-auto pointer-events-none"
      role="dialog"
      tabindex="-1"
    >
      <div class="hs-overlay-animation-target hs-overlay-open:scale-100 hs-overlay-open:opacity-100 scale-95 opacity-0 ease-in-out transition-all duration-200 max-w-md lg:w-full m-3 mx-auto min-h-[calc(100%-56px)] flex items-center">
        <div class="w-full flex flex-col card border border-default-200 shadow-2xs rounded-xl pointer-events-auto">
          <div class="card-header">
            <h3 class="font-semibold text-base text-default-800">Nuevo Producto</h3>
            <button type="button" data-hs-overlay="#modalCrearProducto">
              <Icon icon="lucide:x" class="size-5" />
            </button>
          </div>
          <div class="card-body">
            <div class="grid grid-cols-1 gap-4">
              <div>
                <label class="block mb-1.5 text-sm font-medium text-default-700">Nombre *</label>
                <input v-model="formCrear.nombre" type="text" class="form-input" placeholder="Nombre del producto" />
              </div>
              <div>
                <label class="block mb-1.5 text-sm font-medium text-default-700">Descripción</label>
                <textarea v-model="formCrear.descripcion" class="form-input" rows="3" placeholder="Descripción opcional..."></textarea>
              </div>
            </div>
            <p v-if="errorModal" class="mt-3 text-sm text-danger">{{ errorModal }}</p>
          </div>
          <div class="card-footer flex justify-end gap-2">
            <button type="button" class="btn bg-transparent border-0 text-danger hover:bg-danger/10" data-hs-overlay="#modalCrearProducto">Cancelar</button>
            <button type="button" class="btn bg-primary text-white" :disabled="guardando" @click="crear">
              <Icon v-if="guardando" icon="lucide:loader-circle" class="size-4 me-1 animate-spin" />
              Guardar
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Modal Editar -->
    <div
      id="modalEditarProducto"
      class="hs-overlay hidden size-full fixed top-0 start-0 z-80 overflow-x-hidden overflow-y-auto pointer-events-none"
      role="dialog"
      tabindex="-1"
    >
      <div class="hs-overlay-animation-target hs-overlay-open:scale-100 hs-overlay-open:opacity-100 scale-95 opacity-0 ease-in-out transition-all duration-200 max-w-md lg:w-full m-3 mx-auto min-h-[calc(100%-56px)] flex items-center">
        <div class="w-full flex flex-col card border border-default-200 shadow-2xs rounded-xl pointer-events-auto">
          <div class="card-header">
            <h3 class="font-semibold text-base text-default-800">Editar Producto</h3>
            <button type="button" data-hs-overlay="#modalEditarProducto">
              <Icon icon="lucide:x" class="size-5" />
            </button>
          </div>
          <div class="card-body">
            <div class="grid grid-cols-1 gap-4">
              <div>
                <label class="block mb-1.5 text-sm font-medium text-default-700">Nombre *</label>
                <input v-model="formEditar.nombre" type="text" class="form-input" />
              </div>
              <div>
                <label class="block mb-1.5 text-sm font-medium text-default-700">Descripción</label>
                <textarea v-model="formEditar.descripcion" class="form-input" rows="3"></textarea>
              </div>
            </div>
            <p v-if="errorModal" class="mt-3 text-sm text-danger">{{ errorModal }}</p>
          </div>
          <div class="card-footer flex justify-end gap-2">
            <button type="button" class="btn bg-transparent border-0 text-danger hover:bg-danger/10" data-hs-overlay="#modalEditarProducto">Cancelar</button>
            <button type="button" class="btn bg-primary text-white" :disabled="guardando" @click="editar">
              <Icon v-if="guardando" icon="lucide:loader-circle" class="size-4 me-1 animate-spin" />
              Actualizar
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Modal Eliminar -->
    <div
      id="modalEliminarProducto"
      class="hs-overlay hidden size-full fixed top-0 start-0 z-80 overflow-x-hidden overflow-y-auto pointer-events-none"
      role="dialog"
      tabindex="-1"
    >
      <div class="hs-overlay-animation-target hs-overlay-open:scale-100 hs-overlay-open:opacity-100 scale-95 opacity-0 ease-in-out transition-all duration-200 md:w-sm m-3 mx-auto min-h-[calc(100%-56px)] flex items-center">
        <div class="w-full flex flex-col card shadow-2xs border border-default-200 rounded-xl pointer-events-auto px-6 py-8 relative">
          <div class="absolute top-3 end-3">
            <button type="button" data-hs-overlay="#modalEliminarProducto">
              <Icon icon="lucide:x" class="size-5" />
            </button>
          </div>
          <div class="text-center">
            <div class="flex justify-center mb-4">
              <div class="flex size-12 bg-danger/10 rounded-full items-center justify-center">
                <Icon icon="lucide:trash-2" class="size-6 text-danger" />
              </div>
            </div>
            <h5 class="mb-1 text-lg font-semibold text-default-800">¿Estás seguro?</h5>
            <p class="text-default-500 text-sm">
              Se eliminará el producto <strong>{{ seleccionado?.nombre }}</strong>.
            </p>
            <p v-if="errorModal" class="mt-2 text-sm text-danger">{{ errorModal }}</p>
            <div class="mt-5 flex gap-2 justify-center">
              <button class="btn text-default-600 bg-transparent hover:bg-default-100" data-hs-overlay="#modalEliminarProducto">Cancelar</button>
              <button class="btn bg-danger text-white" :disabled="guardando" @click="eliminar">
                <Icon v-if="guardando" icon="lucide:loader-circle" class="size-4 me-1 animate-spin" />
                Sí, eliminar
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </Vertical>
</template>

<script setup lang="ts">
import { ref, onMounted, nextTick } from 'vue'
import { Icon } from '@iconify/vue'
import PageTitle from '@/components/PageTitle.vue'
import Vertical from '@/layouts/vertical.vue'
import { comprasService } from '@/services/compras.service'
import type { Producto, ProductoCreate, ProductoUpdate } from '@/types/api'

const productos = ref<Producto[]>([])
const loading = ref(false)
const error = ref<string | null>(null)
const guardando = ref(false)
const errorModal = ref<string | null>(null)
const seleccionado = ref<Producto | null>(null)

const formCrear = ref<ProductoCreate>({ nombre: '', descripcion: '' })
const formEditar = ref<ProductoUpdate>({})

async function cargar() {
  loading.value = true
  error.value = null
  try {
    productos.value = await comprasService.getProductos()
  } catch {
    error.value = 'Error al cargar productos.'
  } finally {
    loading.value = false
  }
}

function abrirEditar(p: Producto) {
  seleccionado.value = p
  formEditar.value = { nombre: p.nombre, descripcion: p.descripcion ?? '' }
  errorModal.value = null
  nextTick(() => window.HSOverlay?.open('#modalEditarProducto'))
}

function abrirEliminar(p: Producto) {
  seleccionado.value = p
  errorModal.value = null
  nextTick(() => window.HSOverlay?.open('#modalEliminarProducto'))
}

async function crear() {
  if (!formCrear.value.nombre) {
    errorModal.value = 'El nombre es obligatorio.'
    return
  }
  guardando.value = true
  errorModal.value = null
  try {
    await comprasService.createProducto(formCrear.value)
    formCrear.value = { nombre: '', descripcion: '' }
    await cargar()
    await nextTick()
    window.HSOverlay?.close('#modalCrearProducto')
  } catch (e: any) {
    errorModal.value = e?.response?.data?.detail ?? 'Error al crear producto.'
  } finally {
    guardando.value = false
  }
}

async function editar() {
  if (!seleccionado.value) return
  guardando.value = true
  errorModal.value = null
  try {
    await comprasService.updateProducto(seleccionado.value.id_producto, formEditar.value)
    await cargar()
    await nextTick()
    window.HSOverlay?.close('#modalEditarProducto')
  } catch (e: any) {
    errorModal.value = e?.response?.data?.detail ?? 'Error al actualizar producto.'
  } finally {
    guardando.value = false
  }
}

async function eliminar() {
  if (!seleccionado.value) return
  guardando.value = true
  errorModal.value = null
  try {
    await comprasService.deleteProducto(seleccionado.value.id_producto)
    await cargar()
    await nextTick()
    window.HSOverlay?.close('#modalEliminarProducto')
  } catch (e: any) {
    errorModal.value = e?.response?.data?.detail ?? 'Error al eliminar producto.'
  } finally {
    guardando.value = false
  }
}

onMounted(cargar)
</script>
