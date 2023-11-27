import { IMaximumAccounts } from '@/types/data'

export const MODGUT_ROLES = ['Super Super Admin']
export const S1_RESERVED_ROLES = [...MODGUT_ROLES, 'Super Admin']
export const PARTNER_ROLES = [...S1_RESERVED_ROLES, 'Admin']
export const AFFILIATE_ROLES = ['Site Admin', 'Doctor', 'Nurse']

export const MAXIMUM_ACCOUNTS_INIT_STATE: IMaximumAccounts = {
  'Super Admin': 0,
  'Admin': 0,
  'Site Admin': 0,
  'Doctor': 0,
  'Nurse': 0,
}

import { AccountStatus } from '@/types/data'
export const ACCOUNT_STATUSES: AccountStatus[] = ['inactive', 'active']