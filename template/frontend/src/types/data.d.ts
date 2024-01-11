import { StringNode } from 'tailwindcss/src/value-parser'
import { IChoice, ILocaleChoice, ILocaleLabel, Severity } from '.'

export type NameTitle = 'Mr.' | 'Mrs.' | 'Ms.' // TODO: | 'Miss' | 'Master'
export type Gender = 'male' | 'female'
export type AffiliateStatus = 'active' | 'inactive'
export type AccountStatus = 'active' | 'inactive'

export interface ITitleGenderMap {
  'Mr.': Gender
  'Mrs.': Gender
  'Ms.': Gender
  // TODO: 'Miss': Gender
  // TODO: 'Master': Gender
}

// Partner ------------------------------------------

export interface IPartner {
  id: number | null
  name: string
  type: string
  location: string
  domain_slug: string
  primary_email: string
  inter_call_code: string
  primary_mobile: string
  // Configuration
  A1_1_is_order_noti_from_modgut_to_partner_customer_allowed: boolean
  A2_2_is_market_noti_from_modgut_to_partner_customer_allowed: boolean
  B1_email_notification_language: string
  B2_1_noti_recipient_org: string
  B2_1_1_noti_from_modgut_to_partner_email: string | null
  B3_1_noti_from_partner_to_affiliate_required: boolean
  B4_1_noti_from_affiliate_to_partner_required: boolean
  B4_2_noti_from_affiliate_to_partner_email: string | null
  C1_is_lifestyle_questionnaire_required: boolean
  C2_is_lifestyle_questionnaire_mandatory: boolean
}

export interface IWebConfig {
  C1_is_lifestyle_questionnaire_required: boolean
  C2_is_lifestyle_questionnaire_mandatory: boolean
}

// Affiliate ----------------------------------------

export interface IAffiliate {
  id: string | null
  name: string
  location: string
  type: string
  primary_email: string
  is_active: boolean
}

export interface IAffiliateIdentifier {
  id: string
  name: string
  display: string
}

export interface IRelatedAffiliate {
  affiliate: IAffiliate
  hn: string
  number_of_registered_kit: number
}

// Test Kit -----------------------------------------

export interface ITestKit {
  lab_number: string
  hash_code: string
  affiliate: IAffiliate
  test_package: string
  consent: IConsentInfo
  doctor_partner: IAccountProfile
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
  doctor_partner_id: string | null
}

export interface ITestKitRegistrationStore {
  registration: ITestKitRegistration
  customer: ICustomerProfile
}

export interface ITestKitPackage {
  package_name: string
  package_account_type: string
}

export interface ITestKitRelatedInfo {
  lab_test: ITestKit
  test_order: ITestOrder
  customer: ICustomerProfile
  disabled_questionnaire: boolean
}

export interface ITestKitInfo {
  hash_code: string
  package: string
  doctor_partner: string
  affiliate: string
  location: string
  register_date: string
  consent_date: string
  consent_destination: string
  consent_type: string
  consent_requester: string | null
}

export interface ITestKitAffiliateInfo {
  hn: string
  affiliate: string
  location: string
}

export interface ITestOrder {
  order_id: string
  received_date: string
  gen_report_date: string
  show_report2partner_date: string
}

export interface ITestOrderInfo {
  order_id: string
  lab_number: string
  received_date: string
  gen_report_date: string
  show_report2partner_date: string
}

// Account ------------------------------------------

export interface IRolePermission {
  label: string
  permission: string | boolean
}

export interface IDisplayRole {
  name: string
  deletable: boolean
}

export interface IAccount {
  id: string | null
  first_name: string
  middle_name: string
  last_name: string
  email: string | undefined
  inter_call_code: string | undefined
  account_mobile: string | undefined
  affiliate: IAffiliate | null | undefined
  roles: IAccountRole[]
  is_active: boolean
}

export interface IAccountRole {
  system_role: string
  display_role: string
}

export interface IMaximumAccounts {
  'Super Admin'?: number
  'Admin'?: number
  'Site Admin'?: number
  'Doctor'?: number
  'Nurse'?: number
}

export interface IAccountDT {
  id: string
  fullname: string
  email: string | undefined
  inter_call_code: string | undefined
  account_mobile: string | undefined
  affiliate: string | null | undefined
  location: string | null | undefined
  roles: IAccountRole[]
  is_active: boolean
}

export interface IAccountProfile {
  id: string
  first_name: string
  middle_name: string
  last_name: string
  email: string
  inter_call_code: string | undefined
  account_mobile: string | undefined
  affiliate: string | null | undefined
  location: string | null | undefined
  roles: IAccountRole[]
  is_active: boolean
}

export interface IAccountAuthStore {
  id: string | null
  username: string
  first_name: string
  middle_name: string
  last_name: string
  roles: IAccountRole[]
  partner_id: number | null
  affiliate: IAffiliate | null
  permissions: Array
}

// Customer -----------------------------------------

export interface ICustomer {
  id: number
  hn: string
  first_name: string
  middle_name: string
  last_name: string
  number_of_registered_kit: number
  affiliate: IAffiliate
  status: string
}

export interface ICustomerDT {
  id: number
  hn: string
  fullname: string
  affiliate: string
  location: string
  number_of_registered_kit: number
  status: string
}

export interface IRelatedAffiliateDT {
  id: number
  hn: string
  affiliate: string
  location: string
  number_of_registered_kit: number
  is_active: boolean
}

export interface ICustomerExistingDT {
  id: number
  hn: string
  fullname: string
  affiliate: string
  location: string
  number_of_registered_kit: number
}

export interface ICustomerProfile {
  id: number | undefined
  hn: string
  affiliates: IRelatedAffiliate[]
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
  have_underlying_disease: boolean | null
  have_abnormality: boolean | null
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

// Consent ------------------------------------------

export interface IConsentInfo {
  amount: number
  type: string
  consent_date: string
  consent_destination: string
  requester: string | null
}

export interface IConsentNotify {
  id: number
  token: string
}

export interface IConsentRequestChannelStore {
  account_mobile: string
  email: string
}

// Questionnaire ------------------------------------

export interface IQuestionnaire {
  [key: string]: IQuestion
}

export interface IQuestionnaireAnswer {
  id: number
  finish_p1: string | null
  finish_p2: string | null
  finish_p3: string | null
  [key: string]: string | string[] | null | undefined
}

export interface IQuestion {
  question: ILocaleLabel
  type: 'radio' | 'checkbox' | 'tags'
  required: boolean
  answer: string | string[] | null | undefined
  choices: ILocaleChoice[]
  description: ILocaleLabel | null | undefined
  descriptionType: Severity
}
