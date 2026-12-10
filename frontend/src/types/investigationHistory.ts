export interface InvestigationHistoryItem {
  id: string
  current_month: string
  created_at: string
  question: string
}

export interface InvestigationMessage {
  id: string
  role: 'user' | 'assistant'
  content: string
  created_at: string
}

export interface InvestigationDetail {
  id: string
  current_month: string
  created_at: string
  messages: InvestigationMessage[]
}