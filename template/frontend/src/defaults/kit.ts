import {
  ITestKitInfo,
  ITestKitAffiliateInfo,
  ITestKitRegistration,
  ITestKitDT,
  ITestOrderInfo,
  ITestKitCard,
  ITestKitPackage,
} from '@/types/data'

export const ESTIMATED_STATUSES = ['In Process of Analysis']

export const MASK_LAB_NUMBER = '***-***-****'

export const TEST_KIT_PACKAGE_INIT_STATE: ITestKitPackage = {
  package_name: '',
  package_account_type: '',
  package_id: '',
}

export const TEST_KIT_INFO_INIT_STATE: ITestKitInfo = {
  hash_code: '',
  test_package: TEST_KIT_PACKAGE_INIT_STATE,
  doctor_partner: '',
  affiliate: { th: '', en: '' },
  location: '',
  register_date: '',
  consent_type: '',
  consent_date: '',
  consent_destination: '',
  consent_medthod: '',
  consent_requester: '',
  status: '',
  partner_report_status: null,
  lab_number: '',
  consent_provider: ''
}

export const TEST_KIT_AFFILIATE_INFO_INIT_STATE: ITestKitAffiliateInfo = {
  hn: '',
  affiliate: { th: '', en: '' },
  location: '',
}

export const TEST_KIT_REGISTRATION_INIT_STATE: ITestKitRegistration = {
  hash_code: '',
  lab_number: '',
  doctor_partner_id: null,
}

export const TEST_KIT_DT_INIT_STATE: ITestKitDT = {
  lab_number: '',
  hash_code: '',
  hn: '',
  customer: '',
  affiliate: { th: '', en: '' },
  location: '',
  status: '',
  estimate_date: '',
  register_date: '',
  show_report2partner_date: '',
  show_report2partner_doctor_date: '',
  questionnaire_status: '',
}

export const TEST_ORDER_INFO_INIT_STATE: ITestOrderInfo = {
  order_id: '',
  lab_number: '',
  received_date: '',
  gen_report_date: '',
  show_report2partner_date: '',
  show_report2partner_doctor_date: '',
}

export const TEST_KIT_CARD_INIT_STATE: ITestKitCard = {
  hn: '',
  customer: '',
  lab_number: '',
  doctor_partner: '',
  affiliate: { th: '', en: '' },
}
