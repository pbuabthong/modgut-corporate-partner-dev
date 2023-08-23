export type Severity = 'info' | 'success' | 'warning' | 'error'
export type InputBoxType = 'default' | 'dropdown' | 'floatLabelDropdown' | 'floatLabel'
export interface IFilters {
  searches: string[]
  limit: number
}

export interface IDropdownOption {
  label: string
  value: any
}