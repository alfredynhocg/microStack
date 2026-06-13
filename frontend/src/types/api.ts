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
