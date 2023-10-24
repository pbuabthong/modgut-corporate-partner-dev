import type { Data } from 'plotly.js-dist-min'

export interface IDifferentVisualizer {
  previous: number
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

// Plot Data --------------------------------------------

export interface ITreeMapData extends Data {
  maxdepth: number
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

export interface IDashboard {
  affiliate_id: number | null | undefined
  customer: IDifferentVisualizer
  consent: IDifferentVisualizer
  lab_test: IDifferentVisualizer
  order_status: ILabTestVisualizer
  success_status: ISuccessStatusVisualizer
  test_package: ITestPackageVisualizer
}
