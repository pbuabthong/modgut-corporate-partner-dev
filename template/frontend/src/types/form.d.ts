import { InputBoxType } from '.'
import { IAffiliate, IAccount } from './data'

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
