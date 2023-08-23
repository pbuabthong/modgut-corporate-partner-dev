import { IAffiliate, IUser } from './data'

export interface IAffiliateForm {
  [key: string]: {
    dataKey: keyof IAffiliate
    [key: string]: any
  }
}

export interface IUserForm {
  [key: string]: {
    dataKey: keyof IUser
    [key: string]: any
  }
}
