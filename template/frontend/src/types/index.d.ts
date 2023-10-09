export type Severity = 'info' | 'success' | 'warning' | 'error'
export type InputBoxType = 'text' | 'number' | 'date' | 'mask' | 'tags' | 'dropdown' | 'floatLabelDropdown' | 'floatLabel' | 'password'
export type CustomerSectionType = 'info' | 'kits'
export type ConsentChannel = 'mobile' | 'email'

export interface IFilters {
  searches: string[]
  limit: number
}

export interface IDropdownOption {
  label: string
  value: any
}

export interface ITimelineEvent {
  title: string
  subtitle: string
  icon: string
  colorClass?: string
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