import { extend } from 'joi'
import { ILocaleLabel } from '..'

export type ProfileType = 'adult' | 'minor' | 'parent'

export interface ICustomer {
  id: number
  hn: string
  first_name: string
  middle_name: string
  last_name: string
  number_of_registered_kit: number
  affiliate: IAffiliate
  status: string
  parent_id: number | null
  account_type: string
}

export interface ICustomerDT {
  id: number
  hn: string
  fullname: string
  affiliate: ILocaleLabel
  location: string
  number_of_registered_kit: number
  status: string
  parent_id: number | null
  account_type: string
}

export interface IRelatedAffiliateDT {
  id: number
  hn: string
  affiliate: ILocaleLabel
  location: string
  number_of_registered_kit: number
  is_active: boolean
}

export interface ICustomerExistingDT {
  id: number
  hn: string
  fullname: string
  affiliate: ILocaleLabel
  location: string
  number_of_registered_kit: number
  account_type: string
}

export interface IParentProfile {
  id: number | null
  title: string
  first_name: string
  middle_name: string
  last_name: string
  affiliates: IRelatedAffiliate[]
  nationality: string
  identification_card_number: string
  inter_call_code: string | null
  mobile: string | null
  relation: string | null
  hn: string
}

export interface ICustomerProfile extends IParentProfile {
  pref_lang: string
  notify_lang: string
  dob: string
  age_at_reg: number
  gender: string
  religion: string | null
  weight: number
  height: number
  bmi: number
  have_underlying_disease: boolean | null
  have_abnormality: boolean | null
  underlying_diseases: { [key: string]: boolean }
  abnormalities: { [key: string]: boolean }
  other_underlying_diseases: string | null | undefined
  other_abnormalities: string | null | undefined
  have_other_underlying_diseases?: boolean
  have_other_abnomalities?: boolean
  // Config
  allow_edit_by_third_party: boolean
  // Minor Profile
  parent_id: number | null
  relation: string | null
  parent_profile: IParentProfile | null
}

export interface ICustomerIdentifier {
  hn: string
  titleI18N: string
  fullname: string
  dob: string
  parent_titleI18N: string | null | undefined
  parent_fullname: string | null | undefined
}

export interface ICustomerRegistrationIdentifier {
  id: number | undefined
  hn: string
  titleI18N: string
  fullname: string
  dob: string
  parent_identification_card_number: string | null | undefined
  parent_titleI18N: string | null | undefined
  parent_fullname: string | null | undefined
}

export interface IExistingCustomerDT {
  id: number
  identification_card_number: string
  fullname: string
  is_unregistered: boolean
  is_partner_customer: boolean
  is_affiliate_customer: boolean
  account_type: string
  parent_id: number | null
}

interface IExistingCustomer {
  customer: {
    id: number
    hn: string
    is_partner_customer: boolean
    is_affiliate_customer: boolean
  }
  customer_permission: {
    data: {
      is_active: boolean
      is_permitted: boolean
    }
  }
}

interface ICustomerPermissionStatus {
  __is_minor: boolean
  __is_fully_active: boolean
  is_active: boolean
  is_partner_customer: boolean
  is_affiliate_customer: boolean
  parent_is_partner_customer?: boolean
  parent_is_affiliate_customer?: boolean
}