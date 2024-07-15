export interface IConsentInfo {
  amount: number
  consent_method: string
  consent_date: string
  consent_destination: string
  consent_requester: string | null
  consent_type: string
  file_path: string
  consent_provider: string | null
}

export interface IRegPartnerInfo {
  amount: number
  permission_method: string
  permission_date: string
  permission_destination: string
  permission_requester: string | null
  permission_type: string
  file_path: string
}

export interface IConsentNotify {
  id: number
  token: string
}

export interface IConsentRequestChannelStore {
  account_mobile: string
  email: string
}
