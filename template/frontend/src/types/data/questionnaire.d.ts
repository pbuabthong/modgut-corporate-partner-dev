import { Severity, ILocaleChoice, ILocaleLabel } from '..'

export interface IQuestionnaire {
  [key: string]: IQuestion
}

export interface IQuestionnaireAnswer {
  id: number
  start_qtn: string | null
  finish_p1: string | null
  finish_p2: string | null
  finish_p3: string | null
  [key: string]: string | string[] | null | undefined
}

export interface IQuestion {
  question: ILocaleLabel
  type: 'radio' | 'checkbox' | 'tags'
  required: boolean
  answer: string | string[] | null | undefined
  choices: ILocaleChoice[]
  description: ILocaleLabel | null | undefined
  descriptionType: Severity
}
