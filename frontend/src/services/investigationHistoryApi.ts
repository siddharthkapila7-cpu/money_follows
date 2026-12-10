import { apiRequest } from './api'
import type { InvestigationDetail } from '../types/investigationHistory'
import type { InvestigationHistoryItem } from '../types/investigationHistory'

export async function getInvestigationHistory(): Promise<InvestigationHistoryItem[]> {
  return apiRequest<InvestigationHistoryItem[]>(
    '/agent/investigations'
  )
}

export async function getInvestigationDetail(
  investigationId: string
): Promise<InvestigationDetail> {
  return apiRequest<InvestigationDetail>(
    `/agent/investigations/${investigationId}`
  )
}