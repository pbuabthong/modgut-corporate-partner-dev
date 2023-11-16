import { IMaximumAccounts } from '@/types/data'

export const ACCOUNT_ROLE_ADMINS = ['Super Super Admin', 'Super Admin', 'Admin']
export const ACCOUNT_ROLE_AFFILIATES = ['Site Admin', 'Doctor', 'Nurse']

export const MAXIMUM_ACCOUNTS_INIT_STATE: IMaximumAccounts = {
  'Super Admin': 0,
  'Admin': 0,
  'Site Admin': 0,
  'Doctor': 0,
  'Nurse': 0
}
