import { IChoice, IFilters } from '@/types'

export const DEFAULT_LIMIT_SELECTED = 50

export const DEFAULT_FILTERS: IFilters = {
  limit: DEFAULT_LIMIT_SELECTED,
  searches: [],
  toggles: {},
}

export const DEFAULT_FILTERS_ALL: IFilters = {
  limit: -1,
  searches: [],
}

export const DEFAULT_LIMIT_CHOICES: IChoice[] = [
  { label: '50', value: 50 },
  { label: '100', value: 100 },
  { label: '150', value: 150 },
  { label: 'ALL', value: -1 },
]
export const DEFAULT_STATUS_REPLACE_VALUES = [
  ['Active', 'true'],
  ['Inactive', 'false'],
]

export const DEFAULT_ACTIVE_TOGGLER = [
  { field: 'is_active', label: 'action.showOnlyActive', activeValue: true },
]