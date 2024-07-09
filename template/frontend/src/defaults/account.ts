import { IGroupChoice } from '@/types'
import {
  IMaximumAccounts,
  AccountStatus,
  IAccountRole,
  IAccount,
  IAccountProfile,
  IAccountAuthStore,
  IPassword,
} from '@/types/data'

export const MODGUT_ROLES = ['Super Super Admin']
export const S1_RESERVED_ROLES = [...MODGUT_ROLES, 'Super Admin']
export const PARTNER_ROLES = [...S1_RESERVED_ROLES, 'Admin']
export const AFFILIATE_ROLES = ['Site Admin', 'Doctor', 'Nurse']
export const ROLE_PRIORITY = [
  'Super Super Admin',
  'Super Admin',
  'Admin',
  'Site Admin',
  'Doctor',
  'Nurse',
]

export const MAXIMUM_ACCOUNTS_INIT_STATE: IMaximumAccounts = {
  'Super Admin': 0,
  'Admin': 0,
  'Site Admin': 0,
  'Doctor': 0,
  'Nurse': 0,
}

export const NEW_AFFILIATE_MAXIMUM_ACCOUNTS: IMaximumAccounts = {
  'Super Admin': 1,
  'Admin': 1,
  'Site Admin': 1,
  'Doctor': 1,
  'Nurse': 1,
}

export const ACCOUNT_STATUSES: AccountStatus[] = ['inactive', 'active']

export const ACCOUNT_ROLE_INIT_STATE: IAccountRole = { system_role: '', display_role: '' }

export const ACCOUNT_FORM_INIT_STATE: IAccount = {
  id: null,
  first_name: '',
  middle_name: '',
  last_name: '',
  email: '',
  inter_call_code: null,
  account_mobile: null,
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
  inter_call_code: null,
  account_mobile: null,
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

export const ROLE_GROUP_TEMPLATE: IGroupChoice[] = [
  { groupLabel: 'Admin', items: [] },
  { groupLabel: 'Site Admin', items: [] },
  { groupLabel: 'Doctor', items: [] },
  { groupLabel: 'Nurse', items: [] },
]

export const CHANGE_PASSWORD_INIT_STATE: IPassword = {
  current_password: '',
  new_password: '',
  confirm_new_password: '',
}
