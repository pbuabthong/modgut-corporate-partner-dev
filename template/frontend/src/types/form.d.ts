import { IDropdownOption, InputBoxType } from '.'
import { IAffiliate, IAccount, ICustomerProfile } from './data'

interface IFormConfig {
  label: string
  type: InputBoxType
  span: string
  disabled?: boolean
  required?: boolean
  helpText?: string
  // Dropdown
  options?: IDropdownOption[]
  showFilter?: boolean
  isI18nOption?: boolean
  // Date
  lqPresent?: boolean
  // Mask
  mask?: string
}

export interface IAffiliateForm {
  [key: string]: {
    dataKey: keyof IAffiliate
  } & IFormConfig
}

export interface IAccountForm {
  [key: string]: {
    dataKey: keyof IAccount
  } & IFormConfig
}

export interface ICustomerForm {
  [key: string]: {
    dataKey: keyof ICustomerProfile
  } & IFormConfig
}
