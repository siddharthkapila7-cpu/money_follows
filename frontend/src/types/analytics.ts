export interface MonthlySpending {
  month: string
  total_spent: string
  currency: string
  transaction_count: number
}

export interface MonthlyAnalyticsResponse {
  months: MonthlySpending[]
}