<template>
  <Vertical>
    <PageTitle subtitle="Compras" title="Proveedores" />

    <div class="card">
      <div class="card-header">
        <h6 class="card-title">Proveedores ({{ proveedores.length }})</h6>
        <button
          class="btn btn-sm bg-primary text-white"
          data-hs-overlay="#modalCrearProveedor"
          aria-haspopup="dialog"
        >
          <Icon icon="lucide:plus" class="size-4 me-1" />
          Nuevo Proveedor
        </button>
      </div>

      <!-- Tabla -->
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
                    <th class="px-3.5 py-3 font-medium text-start">Razón Social</th>
                    <th class="px-3.5 py-3 font-medium text-start">NIT</th>
                    <th class="px-3.5 py-3 font-medium text-start">Teléfono</th>
                    <th class="px-3.5 py-3 font-medium text-start">Correo</th>
                    <th class="px-3.5 py-3 font-medium text-start">Estado</th>
                    <th class="px-3.5 py-3 font-medium text-start">Acciones</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-default-200">
                  <tr
                    v-for="p in proveedores"
                    :key="p.id_proveedor"
                    class="text-default-800 font-normal whitespace-nowrap"
                  >
                    <td class="px-3.5 py-3 text-sm text-primary">#{{ p.id_proveedor }}</td>
                    <td class="px-3.5 py-3 text-sm font-medium">{{ p.razon_social }}</td>
                    <td class="px-3.5 py-3 text-sm">{{ p.nit }}</td>
                    <td class="px-3.5 py-3 text-sm">{{ p.telefono ?? '—' }}</td>
                    <td class="px-3.5 py-3 text-sm">{{ p.correo ?? '—' }}</td>
                    <td class="px-3.5 py-3 text-sm">
                      <span
                        :class="p.estado
                          ? 'bg-success/10 text-success'
                          : 'bg-danger/10 text-danger'"
                        class="px-2 py-0.5 rounded text-xs font-medium"
                      >
                        {{ p.estado ? 'Activo' : 'Inactivo' }}
                      </span>
                    </td>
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
                  <tr v-if="proveedores.length === 0">
                    <td colspan="7" class="px-3.5 py-8 text-center text-sm text-default-500">
                      No hay proveedores registrados.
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
      id="modalCrearProveedor"
      class="hs-overlay hidden size-full fixed top-0 start-0 z-80 overflow-x-hidden overflow-y-auto pointer-events-none"
      role="dialog"
      tabindex="-1"
    >
      <div class="hs-overlay-animation-target hs-overlay-open:scale-100 hs-overlay-open:opacity-100 scale-95 opacity-0 ease-in-out transition-all duration-200 max-w-lg lg:w-full m-3 mx-auto min-h-[calc(100%-56px)] flex items-center">
        <div class="w-full flex flex-col card border border-default-200 shadow-2xs rounded-xl pointer-events-auto">
          <div class="card-header">
            <h3 class="font-semibold text-base text-default-800">Nuevo Proveedor</h3>
            <button type="button" data-hs-overlay="#modalCrearProveedor">
              <Icon icon="lucide:x" class="size-5" />
            </button>
          </div>
          <div class="card-body overflow-y-auto max-h-[60vh]">
            <div class="grid grid-cols-1 gap-4 lg:grid-cols-2">
              <div class="lg:col-span-2">
                <label class="block mb-1.5 text-sm font-medium text-default-700">Razón Social *</label>
                <input v-model="formCrear.razon_social" type="text" class="form-input" placeholder="Empresa S.A." />
              </div>
              <div>
                <label class="block mb-1.5 text-sm font-medium text-default-700">NIT *</label>
                <input v-model="formCrear.nit" type="text" class="form-input" placeholder="123456789" />
              </div>
              <div>
                <label class="block mb-1.5 text-sm font-medium text-default-700">Teléfono</label>
                <input v-model="formCrear.telefono" type="text" class="form-input" placeholder="77712345" />
              </div>
              <div class="lg:col-span-2">
                <label class="block mb-1.5 text-sm font-medium text-default-700">Correo</label>
                <input v-model="formCrear.correo" type="email" class="form-input" placeholder="proveedor@correo.com" />
              </div>
              <div class="lg:col-span-2">
                <label class="block mb-1.5 text-sm font-medium text-default-700">Dirección</label>
                <input v-model="formCrear.direccion" type="text" class="form-input" placeholder="Av. Principal #123" />
              </div>
            </div>
            <p v-if="errorModal" class="mt-3 text-sm text-danger">{{ errorModal }}</p>
          </div>
          <div class="card-footer flex justify-end gap-2">
            <button
              type="button"
              class="btn bg-transparent border-0 text-danger hover:bg-danger/10"
              data-hs-overlay="#modalCrearProveedor"
            >Cancelar</button>
            <button
              type="button"
              class="btn bg-primary text-white"
              :disabled="guardando"
              @click="crear"
            >
              <Icon v-if="guardando" icon="lucide:loader-circle" class="size-4 me-1 animate-spin" />
              Guardar
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Modal Editar -->
    <div
      id="modalEditarProveedor"
      class="hs-overlay hidden size-full fixed top-0 start-0 z-80 overflow-x-hidden overflow-y-auto pointer-events-none"
      role="dialog"
      tabindex="-1"
    >
      <div class="hs-overlay-animation-target hs-overlay-open:scale-100 hs-overlay-open:opacity-100 scale-95 opacity-0 ease-in-out transition-all duration-200 max-w-lg lg:w-full m-3 mx-auto min-h-[calc(100%-56px)] flex items-center">
        <div class="w-full flex flex-col card border border-default-200 shadow-2xs rounded-xl pointer-events-auto">
          <div class="card-header">
            <h3 class="font-semibold text-base text-default-800">Editar Proveedor</h3>
            <button type="button" data-hs-overlay="#modalEditarProveedor">
              <Icon icon="lucide:x" class="size-5" />
            </button>
          </div>
          <div class="card-body overflow-y-auto max-h-[60vh]">
            <div class="grid grid-cols-1 gap-4 lg:grid-cols-2">
              <div class="lg:col-span-2">
                <label class="block mb-1.5 text-sm font-medium text-default-700">Razón Social *</label>
                <input v-model="formEditar.razon_social" type="text" class="form-input" />
              </div>
              <div>
                <label class="block mb-1.5 text-sm font-medium text-default-700">NIT *</label>
                <input v-model="formEditar.nit" type="text" class="form-input" />
              </div>
              <div>
                <label class="block mb-1.5 text-sm font-medium text-default-700">Teléfono</label>
                <input v-model="formEditar.telefono" type="text" class="form-input" />
              </div>
              <div class="lg:col-span-2">
                <label class="block mb-1.5 text-sm font-medium text-default-700">Correo</label>
                <input v-model="formEditar.correo" type="email" class="form-input" />
              </div>
              <div class="lg:col-span-2">
                <label class="block mb-1.5 text-sm font-medium text-default-700">Dirección</label>
                <input v-model="formEditar.direccion" type="text" class="form-input" />
              </div>
              <div class="lg:col-span-2">
                <label class="block mb-1.5 text-sm font-medium text-default-700">Estado</label>
                <select v-model="formEditar.estado" class="form-input">
                  <option :value="true">Activo</option>
                  <option :value="false">Inactivo</option>
                </select>
              </div>
            </div>
            <p v-if="errorModal" class="mt-3 text-sm text-danger">{{ errorModal }}</p>
          </div>
          <div class="card-footer flex justify-end gap-2">
            <button
              type="button"
              class="btn bg-transparent border-0 text-danger hover:bg-danger/10"
              data-hs-overlay="#modalEditarProveedor"
            >Cancelar</button>
            <button
              type="button"
              class="btn bg-primary text-white"
              :disabled="guardando"
              @click="editar"
            >
              <Icon v-if="guardando" icon="lucide:loader-circle" class="size-4 me-1 animate-spin" />
              Actualizar
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Modal Eliminar -->
    <div
      id="modalEliminarProveedor"
      class="hs-overlay hidden size-full fixed top-0 start-0 z-80 overflow-x-hidden overflow-y-auto pointer-events-none"
      role="dialog"
      tabindex="-1"
    >
      <div class="hs-overlay-animation-target hs-overlay-open:scale-100 hs-overlay-open:opacity-100 scale-95 opacity-0 ease-in-out transition-all duration-200 md:w-sm m-3 mx-auto min-h-[calc(100%-56px)] flex items-center">
        <div class="w-full flex flex-col card shadow-2xs border border-default-200 rounded-xl pointer-events-auto px-6 py-8 relative">
          <div class="absolute top-3 end-3">
            <button type="button" data-hs-overlay="#modalEliminarProveedor">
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
              Se eliminará el proveedor <strong>{{ seleccionado?.razon_social }}</strong>. Esta acción no se puede deshacer.
            </p>
            <p v-if="errorModal" class="mt-2 text-sm text-danger">{{ errorModal }}</p>
            <div class="mt-5 flex gap-2 justify-center">
              <button
                class="btn text-default-600 bg-transparent hover:bg-default-100"
                data-hs-overlay="#modalEliminarProveedor"
              >Cancelar</button>
              <button
                class="btn bg-danger text-white"
                :disabled="guardando"
                @click="eliminar"
              >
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
import type { Proveedor, ProveedorCreate, ProveedorUpdate } from '@/types/api'

const proveedores = ref<Proveedor[]>([])
const loading = ref(false)
const error = ref<string | null>(null)
const guardando = ref(false)
const errorModal = ref<string | null>(null)
const seleccionado = ref<Proveedor | null>(null)

const formCrear = ref<ProveedorCreate>({ razon_social: '', nit: '', telefono: '', correo: '', direccion: '' })
const formEditar = ref<ProveedorUpdate & { razon_social?: string; nit?: string }>({})

async function cargar() {
  loading.value = true
  error.value = null
  try {
    proveedores.value = await comprasService.getProveedores()
  } catch {
    error.value = 'Error al cargar proveedores.'
  } finally {
    loading.value = false
  }
}

function abrirEditar(p: Proveedor) {
  seleccionado.value = p
  formEditar.value = {
    razon_social: p.razon_social,
    nit: p.nit,
    telefono: p.telefono ?? '',
    correo: p.correo ?? '',
    direccion: p.direccion ?? '',
    estado: p.estado,
  }
  errorModal.value = null
  nextTick(() => window.HSOverlay?.open('#modalEditarProveedor'))
}

function abrirEliminar(p: Proveedor) {
  seleccionado.value = p
  errorModal.value = null
  nextTick(() => window.HSOverlay?.open('#modalEliminarProveedor'))
}

async function crear() {
  if (!formCrear.value.razon_social || !formCrear.value.nit) {
    errorModal.value = 'Razón social y NIT son obligatorios.'
    return
  }
  guardando.value = true
  errorModal.value = null
  try {
    await comprasService.createProveedor(formCrear.value)
    formCrear.value = { razon_social: '', nit: '', telefono: '', correo: '', direccion: '' }
    await cargar()
    await nextTick()
    window.HSOverlay?.close('#modalCrearProveedor')
  } catch (e: any) {
    errorModal.value = e?.response?.data?.detail ?? 'Error al crear proveedor.'
  } finally {
    guardando.value = false
  }
}

async function editar() {
  if (!seleccionado.value) return
  guardando.value = true
  errorModal.value = null
  try {
    await comprasService.updateProveedor(seleccionado.value.id_proveedor, formEditar.value)
    await cargar()
    await nextTick()
    window.HSOverlay?.close('#modalEditarProveedor')
  } catch (e: any) {
    errorModal.value = e?.response?.data?.detail ?? 'Error al actualizar proveedor.'
  } finally {
    guardando.value = false
  }
}

async function eliminar() {
  if (!seleccionado.value) return
  guardando.value = true
  errorModal.value = null
  try {
    await comprasService.deleteProveedor(seleccionado.value.id_proveedor)
    await cargar()
    await nextTick()
    window.HSOverlay?.close('#modalEliminarProveedor')
  } catch (e: any) {
    errorModal.value = e?.response?.data?.detail ?? 'Error al eliminar proveedor.'
  } finally {
    guardando.value = false
  }
}

onMounted(cargar)
</script>
