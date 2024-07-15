import { IChoice, IGroupChoice, InputBoxType, LabelCaseType } from '.'
import {
  IAffiliate,
  IAccount,
  ICustomerProfile,
  IParentProfile,
  IAccountProfile,
  ITestKit,
  ITestOrder,
  ITestKitInfo,
  ITestOrderInfo,
  IQuestionnaire,
  ITestKitAffiliateInfo,
} from './data'

interface IValidationState {
  state: boolean
  message: string
}

interface IFormValidationState {
  [key: string]: IValidationState
}

interface IFormConfig {
  dataKey?: string
  label: string
  type?: InputBoxType
  span?: string
  disabled?: boolean
  required?: boolean
  helpText?: string
  isI18n?: boolean
  badge?: string
  badgeTooltip?: string
  caseConverter?: LabelCaseType
  // Dropdown
  options?: IChoice[]
  groupOptions?: IGroupChoice[]
  showFilter?: boolean
  showClear?: boolean
  // Date
  lqPresent?: boolean
  // Mask
  mask?: string
  // Addon
  prefixAddon?: string
  suffixAddon?: string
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

export interface IAccountProfileForm {
  [key: string]: {
    dataKey: keyof IAccountProfile
  } & IFormConfig
}

export interface ICustomerForm {
  [key: string]: {
    dataKey: keyof ICustomerProfile
  } & IFormConfig
}

export interface IParentForm {
  [key: string]: {
    dataKey: keyof IParentProfile
  } & IFormConfig
}

export interface ITestKitForm {
  [key: string]: {
    dataKey: keyof ITestKitInfo
  } & IFormConfig
}

export interface ITestKitAffiliateForm {
  [key: string]: {
    dataKey: keyof ITestKitAffiliateInfo
  } & IFormConfig
}

export interface ITestOrderForm {
  [key: string]: {
    dataKey: keyof ITestOrderInfo
  } & IFormConfig
}

export interface IQTNForm {
  [key: string]: {
    dataKey: keyof IQuestionnaire
  } & IFormConfig
}

export interface IPartnerForm {
  [key: string]: {
    dataKey: keyof IPartner
  } & IFormConfig
}

export interface IMasterForm {
  [key: string]: {
    dataKey: keyof IMaster
  } & IFormConfig
}
