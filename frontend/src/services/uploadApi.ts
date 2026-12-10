import { apiRequest } from './api'

interface UploadResponse {
  message: string
  imported_count: number
}

export async function uploadTransactions(
  file: File
): Promise<UploadResponse> {
  const formData = new FormData()

  formData.append('file', file)

  return apiRequest<UploadResponse>(
    '/transactions/upload',
    {
      method: 'POST',
      body: formData,
    }
  )
}