import { IChoice, IDisplayMessage } from '@/types'
import {
  AffiliateStatus,
  IAccount,
  IAccountProfile,
  IAffiliate,
  ICustomerProfile,
  ITitleGenderMap,
  IConsentInfo,
  ITestKitRegistration,
  IAccountAuthStore,
  ICustomerIdentifier,
  ICustomerRegistrationIdentifier,
  ITestKitDT,
  ITestKitInfo,
  ITestOrderInfo,
  IAccountRole,
  ITestKitAffiliateInfo,
  IPassword,
  ITestKitCard,
  ITestKitPackage,
} from '@/types/data'

// DISPLAY MESSAGE ----------------------------------------------------------

export const INITIAL_DISPLAY_STATE: IDisplayMessage = {
  severity: 'error',
  message: '',
  isShown: false,
}

// MASK ---------------------------------------------------------------------

export const MASK_HN = '99-99-999999'
export const MASK_LAB_NUMBER = '***-***-****'

// DATE ---------------------------------------------------------------------

export const DEFAULT_DATE_DISPLAY_FORMAT = 'DD/MM/YYYY'
export const DEFAULT_DATE_PRIMEVUE_FORMAT = 'dd/mm/yy'

// LIMIT --------------------------------------------------------------------

export const AFFILIATE_TYPE_CHOICES: IChoice[] = [
  { label: 'affiliateType.Hospital', value: 'Hospital' },
  { label: 'affiliateType.Clinic', value: 'Clinic' },
  { label: 'affiliateType.Wellness Center', value: 'Wellness Center' },
  { label: 'affiliateType.Laboratory', value: 'Laboratory' },
]

export const PARTNER_TYPE_CHOICES: IChoice[] = [
  { label: 'partnerType.Group of Hospitals', value: 'Group of Hospitals' },
  { label: 'partnerType.Group of Wellness Centers', value: 'Group of Wellness Centers' },
  { label: 'partnerType.Group of Small Partners', value: 'Group of Small Partners' },
  { label: 'partnerType.Single Hospital', value: 'Single Hospital' },
  { label: 'partnerType.Single Wellness Center', value: 'Single Wellness Center' },
  { label: 'partnerType.Single Clinic', value: 'Single Clinic' },
  { label: 'partnerType.Single Laboratory', value: 'Single Laboratory' },
]

// AFFILIATE ----------------------------------------------------------------

export const AFFILIATE_STATUSES: AffiliateStatus[] = ['inactive', 'active']

export const AFFILIATE_FORM_INIT_STATE: IAffiliate = {
  id: null,
  name_en: '',
  name_th: '',
  location: '',
  type: '',
  primary_email: '',
  is_active: true,
}

// CUSTOMER -----------------------------------------------------------------

export const THAI_NAME_REGEX = /^[ก-๏\s]+$/
export const ENGLISH_NAME_REGEX = /^[a-zA-Z\s]+$/

import UNDERLYING_DISEASES_LIST from '@/assets/json/underlying-diseases.json'
import ABNORMALITIES_LIST from '@/assets/json/abnormalities.json'
export const CUSTOMER_PROFILE_FORM_INIT_STATE: ICustomerProfile = {
  id: undefined,
  hn: '',
  affiliates: [],
  nationality: 'Thai',
  identification_card_number: '',
  pref_lang: 'thai',
  notify_lang: 'thai',
  title: '',
  first_name: '',
  middle_name: '',
  last_name: '',
  dob: '',
  age_at_reg: 0,
  gender: '',
  religion: '',
  weight: 0,
  height: 0,
  bmi: 0,
  inter_call_code: '',
  mobile: '',
  have_underlying_disease: true,
  have_abnormality: true,
  underlying_diseases: { ...UNDERLYING_DISEASES_LIST },
  abnormalities: { ...ABNORMALITIES_LIST },
  other_underlying_diseases: null,
  other_abnormalities: null,
  have_other_underlying_diseases: false,
  have_other_abnomalities: false,
  // Config
  allow_edit_by_third_party: true,
  // Minor Profile
  parent_id: null,
  relation: null
}

export const CUSTOMER_IDENTIFIER_INIT_STATE: ICustomerIdentifier = {
  hn: '',
  fullname: '',
  dob: ''
}

export const CUSTOMER_REGISTRATION_STORE_INIT_STATE: ICustomerRegistrationIdentifier = {
  id: undefined,
  hn: '',
  fullname: '',
  dob: ''
}

import NATIONALITY_LIST from '@/assets/json/nation-wo-th.json'
export const PROFILE_NATIONALITY_OTHER_CHOICES: IChoice[] = NATIONALITY_LIST.map((nation) => ({
  label: nation,
  value: nation,
}))

export const PROFILE_TITLE_CHOICES: IChoice[] = [
  { label: 'nameTitle.mr', value: 'Mr.' },
  { label: 'nameTitle.mrs', value: 'Mrs.' },
  { label: 'nameTitle.ms', value: 'Ms.' },
]

export const MINOR_TITLE_CHOICES: IChoice[] = [
  { label: 'nameTitle.master', value: 'Master' },
  { label: 'nameTitle.miss', value: 'Miss' },
  { label: 'nameTitle.mr', value: 'Mr.' },
  { label: 'nameTitle.ms', value: 'Ms.' },
  { label: 'nameTitle.mrs', value: 'Mrs.' },
]

export const RELATION_CHOICES: IChoice[] = [
  { label: 'relation.child', value: 'child'},
  { label: 'relation.grandchild', value: 'grandchild'}
]

export const PROFILE_RELIGION_CHOICES: IChoice[] = [
  { label: 'religion.buddhism', value: 'buddhism' },
  { label: 'religion.christianity', value: 'christianity' },
  { label: 'religion.islam', value: 'islam' },
  { label: 'religion.hinduism', value: 'hinduism' },
  { label: 'religion.sikhism', value: 'sikhism' },
  { label: 'religion.judaism', value: 'judaism' },
  { label: 'religion.not-specified', value: 'not-specified' },
]

export const TITLE_GENDER_MAP: ITitleGenderMap = {
  'Mr.': 'male',
  'Mrs.': 'female',
  'Ms.': 'female',
  'Miss': 'female',
  'Master': 'male',
}

import INTER_CALL_CODE_LIST from '@/assets/json/callcode.json'
export const INTER_CALL_CODE_CHOICES: IChoice[] = INTER_CALL_CODE_LIST.map((code) => ({
  label: code,
  value: code,
}))

// ACCOUNT ------------------------------------------------------------------

export const ACCOUNT_ROLE_INIT_STATE: IAccountRole = { system_role: '', display_role: '' }

export const ACCOUNT_FORM_INIT_STATE: IAccount = {
  id: null,
  first_name: '',
  middle_name: '',
  last_name: '',
  email: '',
  inter_call_code: '',
  account_mobile: '',
  affiliate: undefined,
  roles: [],
  is_active: true,
}

export const ACCOUNT_PROFILE_INIT_STATE: IAccountProfile = {
  id: '',
  first_name: '',
  middle_name: '',
  last_name: '',
  email: '',
  inter_call_code: '',
  account_mobile: '',
  affiliate: null,
  location: null,
  roles: [],
  is_active: true,
}

export const ACCOUNT_AUTH_STORE_INIT_STATE: IAccountAuthStore = {
  id: null,
  username: '',
  email: '',
  first_name: '',
  middle_name: '',
  last_name: '',
  roles: [],
  partner_id: null,
  affiliate: null,
  permissions: [''],
  has_password: true,
  belong_admin_unit: false,
}

// CONSENT INFO -------------------------------------------------------------

export const CONSENT_INFO_INIT_STATE: IConsentInfo = {
  amount: 0,
  consent_date: '',
  consent_destination: '',
  consent_type: '',
  consent_requester: null,
}

// KITS --------------------------------------------------------------------

export const ESTIMATED_STATUSES = ['In Process of Analysis']

export const TEST_KIT_INFO_INIT_STATE: ITestKitInfo = {
  hash_code: '',
  package: '',
  doctor_partner: '',
  affiliate: { th: '', en: '' },
  location: '',
  register_date: '',
  consent_date: '',
  consent_destination: '',
  consent_type: '',
  consent_requester: '',
  status: '',
  partner_report_status: null,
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

export const TEST_KIT_PACKAGE_INIT_STATE: ITestKitPackage = {
  package_name: '',
  package_account_type: '',
  package_id: '',
}

// MOBILE -------------------------------------------------------------------

export const MOBILE_MASK = '999999999?9'
export const MOBILE_PLACEHOLDER = '0XX XXX XXXX'
export const MOBILE_REGEX = /^[0-9]{9,10}$/

// EMAIL --------------------------------------------------------------------

export const EMAIL_PLACEHOLDER = 'example@email.com'

// PASSWORD ------------------------------------------------------------------

export const CHANGE_PASSWORD_INIT_STATE: IPassword = {
  current_password: '',
  new_password: '',
  confirm_new_password: '',
}
