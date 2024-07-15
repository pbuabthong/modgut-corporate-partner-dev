import { ILocaleLabel } from '..'
import { IAffiliate, IConsentInfo, IAccountProfile, ICustomerProfile, IParentProfile } from '.'

export interface ITestKit {
  lab_number: string
  hash_code: string
  affiliate: IAffiliate
  test_package: ITestKitPackage
  consent: IConsentInfo
  doctor_partner: IAccountProfile
  status: string
  partner_report_status: string | null
  estimate_date: string
  register_date: string
}

export interface ITestKitDT {
  lab_number: string
  hash_code: string
  hn: string
  customer: string
  affiliate: ILocaleLabel
  location: string
  status: string
  estimate_date: string
  register_date: string
  show_report2partner_date: string
  show_report2partner_doctor_date: string
  questionnaire_status: string
}

export interface ITestKitRegistration {
  hash_code: string
  lab_number: string
  doctor_partner_id: string | null
}

export interface ITestKitRegistrationStore {
  registration: ITestKitRegistration
  customer: ICustomerProfile
  parent: IParentProfile | null
  kitPackage: ITestKitPackage
}

export interface ITestKitPackage {
  package_id: string
  package_name: string
  package_account_type?: string
}

export interface ITestKitRelatedInfo {
  lab_test: ITestKit
  test_order: ITestOrder
  customer: ICustomerProfile
  disabled_questionnaire: boolean
}

export interface ITestKitInfo {
  hash_code: string
  status: string
  partner_report_status: string | null
  test_package: ITestKitPackage
  doctor_partner: string
  affiliate: ILocaleLabel
  location: string
  register_date: string
  consent_type: string
  consent_date: string
  consent_destination: string
  consent_method: string
  consent_requester: string | null
  lab_number: string
  consent_provider: string | null
}

export interface ITestKitAffiliateInfo {
  hn: string
  affiliate: ILocaleLabel
  location: string
}

export interface ITestOrder {
  order_id: string
  received_date: string
  gen_report_date: string
  show_report2partner_date: string
  show_report2partner_doctor_date: string
}

export interface ITestOrderInfo {
  order_id: string
  lab_number: string
  received_date: string
  gen_report_date: string
  show_report2partner_date: string
  show_report2partner_doctor_date: string
}

export interface ITestKitCard {
  hn: string
  customer: string
  lab_number: string
  doctor_partner: string
  affiliate: ILocaleLabel
}
