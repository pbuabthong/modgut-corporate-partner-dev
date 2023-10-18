export type NameTitle = 'Mr.' | 'Mrs.' | 'Ms.' // TODO: | 'Miss' | 'Master'
export type Gender = 'male' | 'female'
export type AffiliateStatus = 'active' | 'inactive'

export interface ITitleGenderMap {
  'Mr.': Gender
  'Mrs.': Gender
  'Ms.': Gender
  // TODO: 'Miss': Gender
  // TODO: 'Master': Gender
}

export interface IAffiliate {
  id: number | null
  name: string
  location: string
  type: string
  primary_email: string
  is_active: boolean
}

export interface IAffiliateIdentifier {
  id: number
  name: string
}

export interface ITestKit {
  lab_number: string
  hash_code: string
  customer: ICustomer
  affiliate: IAffiliate
  status: string
  estimate_date: string
  register_date: string
}

export interface ITestKitDT {
  lab_number: string
  hash_code: string
  hn: string
  customer: string
  affiliate: string
  location: string
  status: string
  estimate_date: string
  register_date: string
}

export interface ITestKitRegistration {
  hash_code: string
  lab_number: string
  doctor_partner_id: number | null
}

export interface ITestKitRegistrationStore {
  registration: ITestKitRegistration
  customer: ICustomerProfile
}

export interface ITestKitPackage {
  package_name: string
  package_account_type: string
}

export interface IAccount {
  id: number | null
  first_name: string
  middle_name: string
  last_name: string
  email: string | undefined
  inter_call_code: string | undefined
  account_mobile: string | undefined
  affiliate: IAffiliate | null | undefined
  role: IAccountRole
}

export interface IAccountRole {
  system_role: string
  display_role: string | null
}

export interface IAccountDT {
  id: number
  fullname: string
  email: string | undefined
  inter_call_code: string | undefined
  account_mobile: string | undefined
  affiliate: string | null | undefined
  location: string | null | undefined
  role: IAccountRole
}

export interface IAccountProfile {
  id: number
  first_name: string
  middle_name: string
  last_name: string
  email: string | undefined
  inter_call_code: string | undefined
  account_mobile: string | undefined
  affiliate: string | null | undefined
  location: string | null | undefined
  role: IAccountRole
}

export interface IAccountAuthStore {
  id: number | null
  username: string
  first_name: string
  middle_name: string
  last_name: string
  system_role: string
  display_role: string | null
  partner_id: number | null
  affiliate_id: number | null
  permissions: Array
}

export interface ICustomer {
  id: number
  hn: string
  first_name: string
  middle_name: string
  last_name: string
  registered_kit_amount: number
  affiliate: IAffiliate
  status: string
}

export interface ICustomerDT {
  id: number
  hn: string
  fullname: string
  registered_kit_amount: number
  status: string
}

export interface ICustomerExistingDT {
  id: number
  hn: string
  fullname: string
  affiliate: string
  location: string
  registered_kit_amount: number
}

export interface ICustomerProfile {
  id: number | undefined
  hn: string
  nationality: string
  identification_card_number: string
  pref_lang: string
  notify_lang: string
  title: string
  first_name: string
  middle_name: string
  last_name: string
  dob: string
  age_at_reg: number
  gender: string
  religion: string
  weight: number
  height: number
  bmi: number
  inter_call_code: string
  mobile: string
  have_underlying_disease: boolean
  have_abnormality: boolean
  underlying_diseases: { [key: string]: boolean }
  abnormalities: { [key: string]: boolean }
  other_underlying_diseases: string | null | undefined
  other_abnormalities: string | null | undefined
  have_other_underlying_diseases?: boolean
  have_other_abnomalities?: boolean
}

export interface ICustomerIdentifier {
  hn: string
  fullname: string
}

export interface IConsentInfo {
  amount: number
  method: string
  consent_date: string
  advisor: IAccountProfile
}

export interface IConsentNotify {
  id: number
  token: string
}
