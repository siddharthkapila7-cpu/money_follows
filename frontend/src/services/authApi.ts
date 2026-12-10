
import { apiRequest } from './api'
import { saveToken } from './auth'
import type { LoginResponse, LoginRequest } from '../types/auth'

export async function login(
  email: string,
  password: string
): Promise<void> {
  const credentials: LoginRequest = {
    email,
    password,
  }

  const result = await apiRequest<LoginResponse>('/auth/login', {
    method: 'POST',
    body: JSON.stringify(credentials),
  })

  saveToken(result.access_token)
}
