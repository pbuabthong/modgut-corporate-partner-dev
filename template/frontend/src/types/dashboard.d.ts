import type { Data } from 'plotly.js-dist-min'

export interface IDifferentVisualizer {
  all: number
  previous_month: number
  previous_6_months?: {
    count: number[]
    month_year: string[]
  }
}

export interface ITreeMapVisualizer {
  parents: string[]
  labels: string[]
  values: number[]
}

export interface IBarVisualizer {
  x: string[]
  y: number[]
}

export interface IFunnelVisualizer {
  x: number[]
  y: string[]
  tooltips: string[]
}

export interface IFunnelAreaVisualizer {
  values: number[]
  text: string[]
}

export interface ISunBurstVisualizer {
  parents: string[]
  labels: string[]
  values: number[]
}

export interface ITimeSeriesVisualizer {
  x: string[]
  y: number[]
  name: string
  type?: string
  mode?: string
  fill?: string
  line?: { color?: string }
}

// Specific ---------------------------------------------

export interface ILabTestVisualizer {
  status: {
    full: string[]
    short: string[]
  }
  count: number[]
}

export interface ISuccessStatusVisualizer {
  status: string[]
  count: number[]
  task_group: string[]
  percentage: number[]
}

export interface ITestPackageVisualizer {
  affiliate_id: string[]
  test_package: string[]
  count: number[]
}

export interface ILabTestTimeSeriesVisualizer {
  register_date: string[]
  affiliate_name: string[]
  count: number[]
}

export interface IDashboard {
  affiliate_id: string | null | undefined
  affiliate_list: string[]
  current_month: string
  customer: IDifferentVisualizer
  consent: IDifferentVisualizer
  lab_test: IDifferentVisualizer
  order_status: ILabTestVisualizer
  success_status: ISuccessStatusVisualizer
  test_packages: ITestPackageVisualizer
  time_series: {
    data: ILabTestTimeSeriesVisualizer
    filter_choices: string[]
  }
}
