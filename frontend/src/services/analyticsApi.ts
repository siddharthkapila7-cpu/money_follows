
import { apiRequest } from './api'
import type { MonthlyAnalyticsResponse } from '../types/analytics'

export async function getMonthlyAnalytics(): Promise<MonthlyAnalyticsResponse> {
  return apiRequest<MonthlyAnalyticsResponse>('/analytics/monthly')
}
