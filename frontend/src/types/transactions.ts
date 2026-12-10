export interface Transaction {
  id: string
  amount: string
  transaction_type: 'income' | 'expense'
  transaction_date: string
  merchant: string | null
  description: string | null
  currency: string
  category: string | null
}

export interface TransactionsResponse {
  transactions: Transaction[]
  count: number
  limit: number
  offset: number
}