import { IDropdownOption } from '@/types'
import { IAccount, IAffiliate, ICustomerProfile } from '@/types/data'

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
export const AFFILIATE_FORM_INITIATE_STATE: IAffiliate = {
  id: null,
  name: '',
  location: '',
  type: '',
  email: '',
}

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

export const CUSTOMER_PROFILE_FORM_INITIATE_STATE: ICustomerProfile = {
  hn: '',
  nationality: '',
  identification_card_number: '',
  title: '',
  firstname: '',
  middlename: '',
  lastname: '',
  birth_date: '',
  birth_month: '',
  birth_year: '',
  age: '',
  gender: '',
  religion: '',
  weight: '',
  height: '',
  bmi: '',
  inter_call_code: '',
  mobile: '',
}

export const ACCOUNT_ROLE_OPTIONS: IDropdownOption[] = [
  { label: 'Super Super Admin', value: 'Super Super Admin' },
  { label: 'Super Admin', value: 'Super Admin' },
  { label: 'Admin', value: 'Admin' },
  { label: 'Doctor', value: 'Doctor' },
  { label: 'Nurse', value: 'Nurse' },
]

export const ESTIMATED_STATUSES = ['In Process of Analysis']
