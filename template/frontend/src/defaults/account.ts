import { IGroupChoice } from '@/types'
import { IMaximumAccounts, AccountStatus } from '@/types/data'

export const MODGUT_ROLES = ['Super Super Admin']
export const S1_RESERVED_ROLES = [...MODGUT_ROLES, 'Super Admin']
export const PARTNER_ROLES = [...S1_RESERVED_ROLES, 'Admin']
export const AFFILIATE_ROLES = ['Site Admin', 'Doctor', 'Nurse']
export const ROLE_PRIORITY = ['Super Super Admin', 'Super Admin', 'Admin', 'Site Admin', 'Doctor', 'Nurse']

export const MAXIMUM_ACCOUNTS_INIT_STATE: IMaximumAccounts = {
  'Super Admin': 0,
  'Admin': 0,
  'Site Admin': 0,
  'Doctor': 0,
  'Nurse': 0,
}

export const ACCOUNT_STATUSES: AccountStatus[] = ['inactive', 'active']

export const ROLE_GROUP_TEMPLATE: IGroupChoice[] = [
  { groupLabel: 'Admin', items: [] },
  { groupLabel: 'Site Admin', items: [] },
  { groupLabel: 'Doctor', items: [] },
  { groupLabel: 'Nurse', items: [] },
]
