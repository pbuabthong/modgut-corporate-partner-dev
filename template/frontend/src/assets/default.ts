import { IDropdownOption } from '@/types'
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
  IAccountRole,
  ICustomerIdentifier,
  ITestKitDT,
  ITestKitInfo,
  ITestOrderInfo,
} from '@/types/data'

// DISPLAY MESSAGE ----------------------------------------------------------

export const INITIAL_DISPLAY_STATE = { severity: 'error', message: '', isShown: false }

// MASK ---------------------------------------------------------------------

export const MASK_HN = '99-99-9999'
export const MASK_LAB_NUMBER = '***-***-****'

// DATE ---------------------------------------------------------------------

export const DEFAULT_DATE_DISPLAY_FORMAT = 'DD/MM/YYYY'
export const DEFAULT_DATE_PRIMEVUE_FORMAT = 'dd/mm/yy'

// LIMIT --------------------------------------------------------------------

export const DEFAULT_LIMIT_SELECTED = 50

export const DEFAULT_LIMIT_OPTIONS: IDropdownOption[] = [
  { label: '50', value: 50 },
  { label: '100', value: 100 },
  { label: '150', value: 150 },
  { label: 'ALL', value: -1 },
]

export const AFFILIATE_TYPE_OPTIONS: IDropdownOption[] = [
  { label: 'Hospital', value: 'Hospital' },
  { label: 'Clinic', value: 'Clinic' },
  { label: 'Wellness', value: 'Wellness' },
]

// AFFILIATE ----------------------------------------------------------------

export const AFFILIATE_STATUSES: AffiliateStatus[] = ['inactive', 'active']

export const AFFILIATE_FORM_INITIATE_STATE: IAffiliate = {
  id: null,
  name: '',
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
export const CUSTOMER_PROFILE_FORM_INITIATE_STATE: ICustomerProfile = {
  id: undefined,
  hn: '',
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
}

export const CUSTOMER_IDENTIFIER_INITIATE_STATE: ICustomerIdentifier = {
  hn: '',
  fullname: '',
}

import NATIONALITY_LIST from '@/assets/json/nation-wo-th.json'
export const PROFILE_NATIONALITY_OTHER_OPTIONS: IDropdownOption[] = NATIONALITY_LIST.map(
  (nation) => ({
    label: nation,
    value: nation,
  })
)

export const PROFILE_TITLE_OPTIONS: IDropdownOption[] = [
  { label: 'nameTitle.mr', value: 'Mr.' },
  { label: 'nameTitle.mrs', value: 'Mrs.' },
  { label: 'nameTitle.ms', value: 'Ms.' },
  // { label: 'nameTitle.miss', value: 'Miss' },
  // { label: 'nameTitle.master', value: 'Master' },
]

export const PROFILE_RELIGION_OPTIONS: IDropdownOption[] = [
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
  // 'Miss': 'female',
  // 'Master': 'male',
}

import INTER_CALL_CODE_LIST from '@/assets/json/callcode.json'
import axios from 'axios'
export const INTER_CALL_CODE_OPTIONS: IDropdownOption[] = INTER_CALL_CODE_LIST.map((code) => ({
  label: code,
  value: code,
}))

// ACCOUNT ------------------------------------------------------------------

export const ACCOUNT_ROLE_INITIATE_STATE = { system_role: '', display_role: '' }

export const ACCOUNT_FORM_INITIATE_STATE: IAccount = {
  id: null,
  first_name: '',
  middle_name: '',
  last_name: '',
  email: '',
  inter_call_code: '',
  account_mobile: '',
  affiliate: undefined,
  role: ACCOUNT_ROLE_INITIATE_STATE,
}

export const ACCOUNT_PROFILE_INITIATE_STATE: IAccountProfile = {
  id: 0,
  first_name: '',
  middle_name: '',
  last_name: '',
  email: '',
  inter_call_code: '',
  account_mobile: '',
  affiliate: null,
  location: null,
  role: ACCOUNT_ROLE_INITIATE_STATE,
}

export let ACCOUNT_ROLE_OPTIONS: IDropdownOption[] = []

async function getAllRoleOptions() {
  try {
    // TODO: Optimize to get only once
    const result = await axios.get('/api/staff_account/role')
    ACCOUNT_ROLE_OPTIONS = result.data.all_roles.map((role: IAccountRole) => ({
      label: `${role.display_role} - ${role.system_role}`,
      value: role,
    }))
    return result.data
  } catch (error) {
    console.log(`Error getting roles.`)
  }
}
getAllRoleOptions()

export const ACCOUNT_AUTH_STORE_INITIATE_STATE: IAccountAuthStore = {
  id: null,
  username: '',
  first_name: '',
  middle_name: '',
  last_name: '',
  system_role: '',
  display_role: '',
  partner_id: null,
  affiliate_id: null,
  permissions: [''],
}

// CONSENT INFO -------------------------------------------------------------

export const CONSENT_INFO_INITIATE_STATE: IConsentInfo = {
  amount: 0,
  type: 'email',
  consent_date: '',
  consent_destination: '',
  requester: ACCOUNT_PROFILE_INITIATE_STATE,
}

// KITS --------------------------------------------------------------------

export const ESTIMATED_STATUSES = ['In Process of Analysis']

export const TEST_KIT_INFO_INITIATE_STATE: ITestKitInfo = {
  hash_code: '',
  package: '',
  doctor_partner: '',
  affiliate: '',
  location: '',
  register_date: '',
  consent_date: '',
  consent_destination: '',
  consent_type: '',
  consent_requester: '',
}

export const TEST_KIT_REGISTRATION_INITIATE_STATE: ITestKitRegistration = {
  hash_code: '',
  lab_number: '',
  doctor_partner_id: null,
}

export const TEST_KIT_DT_INITIATE_STATE: ITestKitDT = {
  lab_number: '',
  hash_code: '',
  hn: '',
  customer: '',
  affiliate: '',
  location: '',
  status: '',
  estimate_date: '',
  register_date: '',
}

export const TEST_ORDER_INFO_INITIATE_STATE: ITestOrderInfo = {
  order_id: '',
  lab_number: '',
  received_date: '',
  gen_report_date: '',
  show_report2research_date: '',
}

// MOBILE -------------------------------------------------------------------

export const MOBILE_MASK = '999999999?9'
export const MOBILE_PLACEHOLDER = '0XX XXX XXXX'
export const MOBILE_REGEX = /^[0-9]{9,10}$/

// EMAIL --------------------------------------------------------------------

export const EMAIL_PLACEHOLDER = 'example@email.com'
