import { getToken } from './auth'

const API_BASE_URL = 'http://localhost:8000'

export async function apiRequest<T>(
  endpoint: string,
  options: RequestInit = {}
): Promise<T> {
  const token = getToken()

  const headers = new Headers(options.headers)

 if (!(options.body instanceof URLSearchParams) &&
    !(options.body instanceof FormData)) {
  headers.set('Content-Type', 'application/json')
}

  if (token) {
    headers.set('Authorization', `Bearer ${token}`)
  }

  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    ...options,
    headers,
  })

if (!response.ok) {
  const errorData = await response.json().catch(() => null)

  let message = `Request failed with status ${response.status}`

  if (typeof errorData?.detail === 'string') {
    message = errorData.detail
  } else if (Array.isArray(errorData?.detail)) {
    message = errorData.detail
      .map((item: { msg?: string }) => item.msg || 'Invalid input')
      .join(', ')
  } else if (errorData?.detail) {
    message = JSON.stringify(errorData.detail)
  }

  throw new Error(message)
}

  return response.json() as Promise<T>
}