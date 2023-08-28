export interface IAffiliate {
  id: number | null
  name: string
  location: string
  type: string
  email: string
  status?: string
}

export interface IAffiliateIdentifier {
  id: number | null
  name: string
}

export interface IAccount {
  id: number | null
  firstname: string
  middlename: string
  lastname: string
  email: string
  tel: string
  affiliate: IAffiliate.id | null
  role: string
}

export interface IAccountDisplay {
  id: number | null
  fullname: string
  email: string
  tel: string
  affiliate: IAffiliate.id | null
  role: string
}

export interface ICustomerIdentifier {
  hn: string
  fullname: string
}

export interface ICustomerHealth {
  underlyingDiseases: string[]
  abnormalities: string[]
}