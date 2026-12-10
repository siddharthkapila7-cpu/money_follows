import { apiRequest } from './api'
import type {
  InvestigationRequest,
  InvestigationResponse,
} from '../types/investigation'

export async function investigateSpending(
  question: string
): Promise<InvestigationResponse> {
  const request: InvestigationRequest = {
    question,
    current_month: new Date().toISOString().slice(0, 10),
  }

  return apiRequest<InvestigationResponse>(
    '/agent/investigate',
    {
      method: 'POST',
      body: JSON.stringify(request),
    }
  )
}