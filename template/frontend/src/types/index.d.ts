declare module '@/assets/default' {
  export const DEFAULT_LIMIT_SELECTED: {label: string, value: string}
  export const DEFAULT_LIMIT_OPTIONS: {label: string, value: string}[]
}

export type Severity = 'info' | 'success' | 'warning' | 'error'

export interface IFilters {
  searches: string[]
  limit: number
}
