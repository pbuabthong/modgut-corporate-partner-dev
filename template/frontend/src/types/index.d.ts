export type Severity = 'info' | 'success' | 'warn' | 'error'
export type InputBoxType =
  | 'text'
  | 'number'
  | 'date'
  | 'radio'
  | 'checkbox'
  | 'mask'
  | 'tags'
  | 'dropdown'
  | 'floatLabelDropdown'
  | 'floatLabel'
  | 'password'
  | 'multiSelect'

export type LabelCaseType = 'upper' | 'lower' | 'capitalize' | 'apa'

export type CustomerSectionType = 'info' | 'kits'
export type ConsentChannel = 'mobile' | 'email'

export interface ILocaleLabel {
  th: string
  en: string
}

export interface IFilters {
  searches: string[]
  limit: number
  toggles?: { [key: string]: any }
}

export interface IChoice {
  label: string | ILocaleLabel
  value: any
  superscript?: boolean
  image?: string
  [key: string]: any
}

export interface ILocaleChoice extends IChoice {
  label: ILocaleLabel
}

export interface IGroupChoice {
  groupLabel: string
  items: IChoice[]
}

export interface ITimelineEvent {
  title: string
  subtitle: string
  icon: string
  isLink?: boolean
}

export interface ISelectButtonOption {
  title: string
  value: any
}

export interface IMainNavigation {
  id?: number
  title: string
  routeName: string
  icon: string
  submenus?: IMainNavigation[]
  permissions: string[]
}

export interface IDisplayMessage {
  severity: Severity
  message: string
  isShown: boolean
}
