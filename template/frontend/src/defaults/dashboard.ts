import { IDashboard } from '@/types/dashboard'
import { Config, Layout } from 'plotly.js-dist-min'

export const DEFAULT_PLOTLY_LAYOUT = {
  margin: { l: 0, r: 0, b: 0, t: 0 },
  font: {
    family: 'Bai Jamjuree, sans-serif',
    size: 14,
  },
} as Layout

export const DEFAULT_PLOTLY_CONFIG = {
  displayModeBar: false,
  responsive: true,
} as Config

// Color scheme ---------------------------------------------

export const COLOR_SCHEME_LG = [
  '#004c48',
  '#339990',
  '#00bfaf',
  '#78d0c4',
  '#dd8372',
  '#f8a9a9',
  '#eebcb3',
  '#fbb64e',
  '#FBECB2',
]

export const COLOR_SCHEME_SM = ['#00bfaf', '#dd8372', '#eebcb3', '#fbb64e']

// ---------------------------------------------------------

// Data ----------------------------------------------------

export const DASHBOARD_INIT_STATE: IDashboard = {
  affiliate_id: '',
  affiliate_list: [],
  current_month: '',
  customer: { previous_month: 0, all: 0 },
  consent: { previous_month: 0, all: 0 },
  lab_test: { previous_month: 0, all: 0 },
  order_status: {
    status: { full: [], short: [] },
    count: [],
  },
  success_status: {
    status: [],
    count: [],
    task_group: [],
    percentage: [],
  },
  test_packages: {
    affiliate_id: [],
    test_package: [],
    count: [],
  },
  time_series: {
    data: {
      register_date: [],
      affiliate_name: [],
      count: [],
    },
    filter_choices: []
  },
}
