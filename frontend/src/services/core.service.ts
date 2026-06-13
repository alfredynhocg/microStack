import type { Item, ItemCreate, ItemUpdate } from '@/types/api'
import { coreApi } from './api'

export const coreService = {
  async getItems(): Promise<Item[]> {
    const { data } = await coreApi.get<Item[]>('/api/v1/items/')
    return data
  },

  async getItem(id: number): Promise<Item> {
    const { data } = await coreApi.get<Item>(`/api/v1/items/${id}`)
    return data
  },

  async createItem(payload: ItemCreate): Promise<Item> {
    const { data } = await coreApi.post<Item>('/api/v1/items/', payload)
    return data
  },

  async updateItem(id: number, payload: ItemUpdate): Promise<Item> {
    const { data } = await coreApi.patch<Item>(`/api/v1/items/${id}`, payload)
    return data
  },

  async deleteItem(id: number): Promise<void> {
    await coreApi.delete(`/api/v1/items/${id}`)
  },
}
