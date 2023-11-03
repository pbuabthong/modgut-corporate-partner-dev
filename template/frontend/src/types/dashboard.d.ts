import type { Data } from 'plotly.js-dist-min'

export interface IDifferentVisualizer {
  previous_month: number
  all: number
}

export interface ITreeMapVisualizer {
  parents: string[]
  labels: string[]
  values: number[]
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
  count_status: number[]
}

export interface ISuccessStatusVisualizer {
  status: string[]
  count_status: number[]
  task_group: string[]
  percentage: number[]
}

export interface ITestPackageVisualizer {
  affiliate: string[]
  test_package: string[]
  count_tube: number[]
}

export interface ILabTestTimeSeriesVisualizer {
  date: string[]
  partner: string[]
  affiliate: string[]
  count_tube: number[]
}

export interface IDashboard {
  affiliate_id: number | null | undefined
  affiliate_list: string[]
  current_month: string
  customer: IDifferentVisualizer
  consent: IDifferentVisualizer
  lab_test: IDifferentVisualizer
  order_status: ILabTestVisualizer
  success_status: ISuccessStatusVisualizer
  test_package: ITestPackageVisualizer
  time_series: ILabTestTimeSeriesVisualizer
}
