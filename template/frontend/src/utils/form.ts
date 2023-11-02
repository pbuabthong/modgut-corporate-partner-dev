import { IChoice } from '@/types'
import { ValidationError } from 'joi'

export function getInvalidKeys(ve: ValidationError) {
  if (!ve.details) return []
  return ve.details.map((d) => d.context?.label)
}

export function setFormValidationStates(keys: string[], state = false) {
  return keys.reduce((acc, key) => ({ ...acc, [key]: { state, message: '' } }), {})
}

export function areObjectsEqual(obj1: any, obj2: any) {
  const keys1 = Object.keys(obj1)
  const keys2 = Object.keys(obj2)
  if (keys1.length !== keys2.length) return false
  for (const key of keys1) {
    if (obj1[key] !== obj2[key]) return false
  }
  return true
}

export function createChoices(choices: string[]): IChoice[] {
  return choices.map((choice) => ({ label: choice, value: choice }))
}
