export interface IConsentInfo {
  amount: number
  consent_type: string
  consent_date: string
  consent_destination: string
  consent_requester: string | null
}

export interface IConsentNotify {
  id: number
  token: string
}

export interface IConsentRequestChannelStore {
  account_mobile: string
  email: string
}
