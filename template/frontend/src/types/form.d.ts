import { IDropdownOption, InputBoxType } from '.'
import { IAffiliate, IAccount, ICustomerProfile } from './data'

interface IFormConfig {
  [key: string]: {
    label: string
    type: InputBoxType
    span: string
    disabled?: boolean
    required?: boolean
    helpText?: string
    // Dropdown
    options?: IDropdownOption[]
    showFilter?: boolean
  }
}

export interface IAffiliateForm extends IFormConfig {
  [key: string]: {
    dataKey: keyof IAffiliate
  }
}

export interface IAccountForm extends IFormConfig {
  [key: string]: {
    dataKey: keyof IAccount
  }
}

export interface ICustomerForm extends IFormConfig {
  [key: string]: {
    dataKey: keyof ICustomerProfile
  }
}
