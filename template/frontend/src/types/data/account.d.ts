import { ILocaleLabel } from '..'
import { IAffiliate } from '.'

export type AccountStatus = 'active' | 'inactive'

export interface IRolePermission {
  label: string
  permission: string | boolean
}

export interface IDisplayRole {
  name: string
  deletable: boolean
}

export interface IAccount {
  id: string | null
  first_name: string
  middle_name: string
  last_name: string
  email: string | undefined
  inter_call_code: string | null | undefined
  account_mobile: string | null | undefined
  affiliate: IAffiliate | null | undefined
  roles: IAccountRole[]
  is_active: boolean
}

export interface IAccountRole {
  system_role: string
  display_role: string
}

export interface IMaximumAccounts {
  'Super Admin'?: number
  'Admin'?: number
  'Site Admin'?: number
  'Doctor'?: number
  'Nurse'?: number
}

export interface IAccountDT {
  id: string
  fullname: string
  email: string | undefined
  inter_call_code: string | null | undefined
  account_mobile: string | null | undefined
  affiliate: ILocaleLabel | null | undefined
  location: string | null | undefined
  affiliate_id: string | null | undefined
  roles: IAccountRole[]
  is_active: boolean
}

export interface IAccountProfile {
  id: string
  first_name: string
  middle_name: string
  last_name: string
  email: string
  inter_call_code: string | null | undefined
  account_mobile: string | null | undefined
  affiliate: string | null | undefined
  location: string | null | undefined
  roles: IAccountRole[]
  is_active: boolean
}

export interface IAccountAuthStore {
  id: string | null
  username: string
  email: string
  first_name: string
  middle_name: string
  last_name: string
  roles: IAccountRole[]
  partner_id: number | null
  affiliate: IAffiliate | null
  permissions: string[]
  has_password: boolean
  belong_admin_unit: boolean
}

export interface IPassword {
  current_password: string
  new_password: string
  confirm_new_password: string
}
