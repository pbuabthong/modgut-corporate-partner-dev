import { IChoice } from '@/types'
import { IAccountRole } from '@/types/data'
import { ValidationError } from 'joi'

export function getInvalidKeys(ve: ValidationError) {
  if (!ve.details) return []
  return ve.details.map((d) => d.context?.label)
}

export function setFormValidationStates(keys: string[], state = false) {
  return keys.reduce((acc, key) => ({ ...acc, [key]: { state, message: '' } }), {})
}

export function createRoleChoice(role: IAccountRole): IChoice {
  const label = role.display_role ? `${role.display_role} - ${role.system_role}` : role.system_role
  return { label, value: role, system_role: role.system_role }
}

export function createRoleChoices(roles: IAccountRole[]): IChoice[] {
  return roles.map((role: IAccountRole) => {
    return createRoleChoice(role)
  })
}

export function createChoices(choices: string[]): IChoice[] {
  return choices.map((choice) => ({ label: choice, value: choice }))
}
