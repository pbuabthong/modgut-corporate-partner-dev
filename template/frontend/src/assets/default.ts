import { reactive } from 'vue'
import { IDropdownOption } from '@/types'
import { IAccount, IAffiliate, ICustomerProfile } from '@/types/data'

// DATE

export const DEFAULT_DATE_DISPLAY_FORMAT = 'DD/MM/YYYY'
export const DEFAULT_DATE_PRIMEVUE_FORMAT = 'dd/mm/yy'

// LIMIT

export const DEFAULT_LIMIT_SELECTED = 50

export const DEFAULT_LIMIT_OPTIONS: IDropdownOption[] = [
  { label: '50', value: 50 },
  { label: '100', value: 100 },
  { label: '150', value: 150 },
  { label: 'ALL', value: -1 },
]

export const AFFILIATE_OPTIONS: IDropdownOption[] = [
  { label: 'Hospital', value: 'Hospital' },
  { label: 'Clinic', value: 'Clinic' },
  { label: 'Pharmacy', value: 'Pharmacy' },
  { label: 'Wellness', value: 'Wellness' },
  { label: 'Others', value: 'Others' },
]

// AFFILIATE

export const AFFILIATE_FORM_INITIATE_STATE: IAffiliate = {
  id: null,
  name: '',
  location: '',
  type: '',
  email: '',
}

// CUSTOMER

export const CUSTOMER_PROFILE_FORM_INITIATE_STATE: ICustomerProfile = {
  hn: '',
  nationality: '',
  identification_card_number: '',
  title: '',
  firstname: '',
  middlename: '',
  lastname: '',
  dob: '',
  age: 0,
  gender: '',
  religion: '',
  weight: 0,
  height: 0,
  bmi: 0,
  inter_call_code: '',
  mobile: '',
}

export const PROFILE_PREFIX_OPTIONS: IDropdownOption[] = reactive([
  { label: 'namePrefix.mr', value: 'Mr.' },
  { label: 'namePrefix.mrs', value: 'Mrs.' },
  { label: 'namePrefix.ms', value: 'Ms.' },
  { label: 'namePrefix.miss', value: 'Miss' },
  { label: 'namePrefix.master', value: 'Master' },
])

export const PROFILE_RELIGION_OPTIONS: IDropdownOption[] = [
  { label: 'religion.buddhism', value: 'buddhism' },
  { label: 'religion.christianity', value: 'christianity' },
  { label: 'religion.islam', value: 'islam' },
  { label: 'religion.hinduism', value: 'hinduism' },
  { label: 'religion.sikhism', value: 'sikhism' },
  { label: 'religion.judaism', value: 'judaism' },
  { label: 'religion.not-specified', value: 'not-specified' },
]

// ACCOUNT

export const ACCOUNT_FORM_INITIATE_STATE: IAccount = {
  id: null,
  firstname: '',
  middlename: '',
  lastname: '',
  email: '',
  tel: '',
  affiliate: null,
  role: '',
}

export const ACCOUNT_ROLE_OPTIONS: IDropdownOption[] = [
  { label: 'Super Super Admin', value: 'Super Super Admin' },
  { label: 'Super Admin', value: 'Super Admin' },
  { label: 'Admin', value: 'Admin' },
  { label: 'Doctor', value: 'Doctor' },
  { label: 'Nurse', value: 'Nurse' },
]

// KITS

export const ESTIMATED_STATUSES = ['In Process of Analysis']
