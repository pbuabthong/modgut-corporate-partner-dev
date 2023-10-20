export interface IDifferentVisualizer {
  previous_month: number
  all: number
}

export interface IDashboard {
  affiliate_id: number | null | undefined
  customer: IDifferentVisualizer
  consent: IDifferentVisualizer
  lab_test: IDifferentVisualizer
}
