import { StringNode } from 'tailwindcss/src/value-parser'
import { IChoice, ILocaleChoice, ILocaleLabel, Severity } from '.'

export type NameTitle = 'Mr.' | 'Mrs.' | 'Ms.' | 'Miss' | 'Master'
export type Gender = 'male' | 'female'

export interface ITitleGenderMap {
  'Mr.': Gender
  'Mrs.': Gender
  'Ms.': Gender
  'Miss': Gender
  'Master': Gender
}

export * from './affiliate.d.ts'
export * from './partner.d.ts'
export * from './kit.d.ts'
export * from './account.d.ts'
export * from './customer.d.ts'
export * from './consent.d.ts'
export * from './questionnaire.d.ts'
