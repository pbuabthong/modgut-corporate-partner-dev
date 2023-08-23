import { InputBoxType } from '.'
import { IAffiliate, IUser } from './data'

export interface IAffiliateForm {
  [key: string]: {
    dataKey: keyof IAffiliate
    type?: InputBoxType
    [key: string]: any
  }
}

export interface IUserForm {
  [key: string]: {
    dataKey: keyof IUser
    type?: InputBoxType
    [key: string]: any
  }
}
