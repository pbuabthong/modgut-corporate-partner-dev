export interface IConsentInfo {
  amount: number
  consent_method: string
  consent_date: string
  consent_destination: string
  consent_requester: string | null
  consent_method: string
}

export interface IConsentNotify {
  id: number
  token: string
}

export interface IConsentRequestChannelStore {
  account_mobile: string
  email: string
}
