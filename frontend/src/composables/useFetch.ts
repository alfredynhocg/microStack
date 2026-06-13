import { ref } from 'vue'

export function useFetch<T>(fn: (...args: unknown[]) => Promise<T>) {
  const data = ref<T | null>(null)
  const loading = ref(false)
  const error = ref<string | null>(null)

  async function execute(...args: unknown[]) {
    loading.value = true
    error.value = null
    try {
      data.value = await fn(...args)
    } catch (err: unknown) {
      const msg =
        (err as { response?: { data?: { detail?: string } } })?.response?.data?.detail ??
        'Error inesperado'
      error.value = msg
    } finally {
      loading.value = false
    }
  }

  return { data, loading, error, execute }
}
