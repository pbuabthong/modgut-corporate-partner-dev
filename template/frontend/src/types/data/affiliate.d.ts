export type AffiliateStatus = 'active' | 'inactive'

export interface IAffiliate {
  id: string | null
  name_th: string
  name_en: string
  location: string
  type: string
  primary_email: string
  is_active: boolean
}

export interface IAffiliateIdentifier {
  id: string
  name_th: string
  name_en: string
  display: string
}

export interface IRelatedAffiliate {
  affiliate: IAffiliate
  hn: string
  number_of_registered_kit: number
}
