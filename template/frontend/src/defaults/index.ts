import { IDisplayMessage } from "@/types"

export const DEFAULT_DATE_DISPLAY_FORMAT = 'DD/MM/YYYY'
export const DEFAULT_DATE_PRIMEVUE_FORMAT = 'dd/mm/yy'

export const INITIAL_DISPLAY_STATE: IDisplayMessage = {
  severity: 'error',
  message: '',
  isShown: false,
}

export * from './account'
export * from './affiliate'
export * from './contact'
export * from './customer'
export * from './dashboard'
export * from './filtering'
export * from './form'
export * from './kit'
export * from './notification'
export * from './partner'
export * from './sorting'