import { InputBoxType } from '.'
import { IAffiliate, IAccount, ICustomerProfile } from './data'

export interface IAffiliateForm {
  [key: string]: {
    dataKey: keyof IAffiliate
    type?: InputBoxType
    [key: string]: any
  }
}

export interface IAccountForm {
  [key: string]: {
    dataKey: keyof IAccount
    type?: InputBoxType
    [key: string]: any
  }
}

export interface ICustomerForm {
  [key: string]: {
    dataKey: keyof ICustomerProfile
    label: string
    type: string
    span: string
    disabled?: boolean
  }
}
