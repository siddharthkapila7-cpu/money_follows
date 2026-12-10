import { apiRequest } from './api'
import type { TransactionsResponse } from '../types/transactions'

export async function getTransactions(
  limit = 20,
  offset = 0
): Promise<TransactionsResponse> {
  return apiRequest<TransactionsResponse>(
    `/transactions?limit=${limit}&offset=${offset}`
  )
}