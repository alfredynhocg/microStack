import { defineStore } from 'pinia'
import { computed, ref } from 'vue'
import { authService } from '@/services/auth.service'
import { authApi, coreApi, comprasApi } from '@/services/api'
import type { User } from '@/types/api'

export const useAuthStore = defineStore('auth', () => {
  const token = ref<string | null>(localStorage.getItem('access_token'))
  const user = ref<User | null>(null)

  const isAuthenticated = computed(() => !!token.value)

  function setAuthHeader(jwt: string | null) {
    const header = jwt ? `Bearer ${jwt}` : ''
    authApi.defaults.headers.common['Authorization'] = header
    coreApi.defaults.headers.common['Authorization'] = header
    comprasApi.defaults.headers.common['Authorization'] = header
  }

  async function login(email: string, password: string) {
    const tokenData = await authService.login(email, password)
    token.value = tokenData.access_token
    localStorage.setItem('access_token', tokenData.access_token)
    setAuthHeader(tokenData.access_token)
    user.value = await authService.getMe()
  }

  async function fetchMe() {
    if (!token.value) return
    setAuthHeader(token.value)
    try {
      user.value = await authService.getMe()
    } catch {
      logout()
    }
  }

  function logout() {
    token.value = null
    user.value = null
    localStorage.removeItem('access_token')
    setAuthHeader(null)
  }

  if (token.value) {
    setAuthHeader(token.value)
  }

  return { token, user, isAuthenticated, login, logout, fetchMe }
})
