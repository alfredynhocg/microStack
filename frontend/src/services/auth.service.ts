import type { Token, User, UserCreate } from '@/types/api'
import { authApi } from './api'

export const authService = {
  async login(email: string, password: string): Promise<Token> {
    const form = new URLSearchParams({ username: email, password })
    const { data } = await authApi.post<Token>('/api/v1/auth/token', form, {
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    })
    return data
  },

  async register(payload: UserCreate): Promise<User> {
    const { data } = await authApi.post<User>('/api/v1/users/', payload)
    return data
  },

  async getMe(): Promise<User> {
    const { data } = await authApi.get<User>('/api/v1/users/me')
    return data
  },
}
