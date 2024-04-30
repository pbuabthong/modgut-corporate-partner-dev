import { IAccount } from './account'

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
  name: ILocaleLabel
  display: ILocaleLabel
}

export interface IRelatedAffiliate {
  affiliate: IAffiliate
  hn: string
  number_of_registered_kit: number
}

export interface IAffilateWithSiteAdmin {
  affiliate: IAffiliate
  site_admin: IAccount
}
