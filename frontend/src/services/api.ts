import axios, { type AxiosInstance } from 'axios'

function createApiInstance(baseURL: string): AxiosInstance {
  return axios.create({
    baseURL,
    timeout: 10_000,
    headers: { 'Content-Type': 'application/json' },
  })
}

export const authApi = createApiInstance(import.meta.env.VITE_AUTH_SERVICE_URL as string)
export const coreApi = createApiInstance(import.meta.env.VITE_CORE_SERVICE_URL as string)
export const comprasApi = createApiInstance(import.meta.env.VITE_COMPRAS_SERVICE_URL as string)
