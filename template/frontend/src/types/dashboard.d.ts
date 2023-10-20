export interface IDifferentVisualizer {
  previous_month: number
  all: number
}

export interface ITreeMapVisualizer {
  type: 'treemap'
  parents: string[]
  labels: string[]
  values: number[]
}

export interface IDashboard {
  affiliate_id: number | null | undefined
  customer: IDifferentVisualizer
  consent: IDifferentVisualizer
  lab_test: IDifferentVisualizer
  test_package: ITreeMapVisualizer
}
