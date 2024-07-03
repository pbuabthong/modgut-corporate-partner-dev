import dayjs from 'dayjs'
import { ValidationError } from 'joi'

import { ROLE_GROUP_TEMPLATE } from '@/defaults/account'
import { IChoice, IGroupChoice } from '@/types'
import { IAccountRole } from '@/types/data'

export const ALLOW_EMPTY = ['', null]

export function getInvalidKeys(ve: ValidationError) {
  if (!ve.details) return []
  return ve.details.map((d) => d.context?.label)
}

export function setFormValidationStates(keys: string[], state = false) {
  return keys.reduce((acc, key) => ({ ...acc, [key]: { state, message: '' } }), {})
}

export function createRoleChoice(role: IAccountRole, disabled: boolean = false): IChoice {
  return {
    label: role.display_role,
    value: role,
    system_role: role.system_role,
    disabled: disabled,
  }
}

export function createRoleChoices(roles: IAccountRole[]): IGroupChoice[] {
  const groups: IGroupChoice[] = JSON.parse(JSON.stringify(ROLE_GROUP_TEMPLATE))
  roles.forEach((role: IAccountRole) => {
    const choice = createRoleChoice(role)
    const group = groups.find((g) => g.groupLabel === role.system_role)
    if (group) group.items.push(choice)
  })
  return groups
}

export function createChoices(choices: string[]): IChoice[] {
  return choices.map((choice) => ({ label: choice, value: choice }))
}

export function isDiffer(beforeChange: any, afterChange: any) {
  var dataBeforeChange = JSON.stringify(beforeChange)
  var dataAfterChange = JSON.stringify(afterChange)
  return dataBeforeChange != dataAfterChange
}

export function hasID(id: any) {
  return !ALLOW_EMPTY.includes(id as any)
}

export function generateTemporaryID(prefix: string = '') {
  return `TEMP_${prefix}${dayjs().unix()}`
}

export function generateTemporaryIDNumber() {
  return dayjs().unix()
}
