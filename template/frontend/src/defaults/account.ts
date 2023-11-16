import { IMaximumAccounts } from '@/types/data'

export const S1_RESERVED_ROLES = ['Super Super Admin', 'Super Admin']
export const HIGH_LEVEL_ROLES = [...S1_RESERVED_ROLES, 'Admin']
export const AFFILIATE_ROLES = ['Site Admin', 'Doctor', 'Nurse']

export const MAXIMUM_ACCOUNTS_INIT_STATE: IMaximumAccounts = {
  'Super Admin': 0,
  'Admin': 0,
  'Site Admin': 0,
  'Doctor': 0,
  'Nurse': 0,
}
