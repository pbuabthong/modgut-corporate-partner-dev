import dayjs from 'dayjs'
import { TITLE_GENDER_MAP } from '@/defaults'
import { IAccountRole, NameTitle } from '@/types/data'

import defaultAbnormalities from '@/assets/json/abnormalities.json'
import defaultUnderlyingDiseases from '@/assets/json/underlying-diseases.json'
interface SeparatedName {
  first_name: string
  middle_name: string
  last_name: string
  [key: string]: any
}

interface AccountWithRole {
  roles: IAccountRole[]
  [key: string]: any
}

export function getFullname(customer: SeparatedName) {
  if (!customer) return ''
  const fn = customer.first_name
  const mn = customer.middle_name
  const ln = customer.last_name
  if (!fn && !mn && !ln) return ''
  if ([null, undefined, ''].includes(mn)) return `${fn} ${ln}`
  return `${fn} ${mn} ${ln}`
}

export function getDisplayRoles(account: AccountWithRole) {
  return account.roles.map((role) => role.display_role)
}

export function getSystemRoles(account: AccountWithRole) {
  return account.roles.map((role) => role.system_role)
}

export function getBMI(weight: number, height: number) {
  const bmi = weight / (height / 100) ** 2
  return parseFloat(bmi.toFixed(2))
}

export function getGender(title: NameTitle) {
  return TITLE_GENDER_MAP[title]
}

export function getTitleI18N(customer: SeparatedName) {
  if (!customer.title) return ''
  return `nameTitle.${customer.title.toLowerCase().replaceAll('.', '')}`
}

export function checkValidThaiCitizenId(cid: string) {
  // STEP 1 - get only first 12 digits
  let sum = 0
  for (let i = 0; i < 12; i++) {
    // STEP 2 - multiply each digit with each index (reverse)
    // STEP 3 - sum multiply value together
    sum += parseInt(cid.charAt(i)) * (13 - i)
  }
  // STEP 4 - mod sum with 11
  let mod = sum % 11
  // STEP 5 - subtract 11 with mod, then mod 10 to get unit
  let check = (11 - mod) % 10
  // STEP 6 - if check is match the digit 13th is correct
  if (check == parseInt(cid.charAt(12))) return true
  return false
}

export function getAge(dob: string) {
  return dayjs().diff(dayjs(dob), 'year')
}

// Format health data from null to empty string to prevent radio button uncheck
export function formatNullHealthData(health: boolean | null) {
  if (health === null) return ''
  return health
}

// Format health data from empty string to null
export function formatEmptyHealthData(health: boolean | '') {
  if (health === '') return null
  return health
}

// Simplify health data from {key: boolean} to [key]
export function simplifyHealthData(health: { [key: string]: boolean }) {
  return Object.entries(health)
    .filter(([_, state]) => state)
    .map(([key, _]) => key)
}

// Format back to {key: boolean} from [key]
export function formatHealthData(health: string[], type: 'underlyingDiseases' | 'abnormalities') {
  let healthObject: { [key: string]: boolean } = {}
  if (type === 'underlyingDiseases') healthObject = { ...defaultUnderlyingDiseases }
  if (type === 'abnormalities') healthObject = { ...defaultAbnormalities }
  health.forEach((key: string) => (healthObject[key] = true))
  return healthObject
}

// Format other health data from string[] to string | null
export function formatOtherHealthData(health: string[]) {
  if (health.length === 0) return null
  return health.join(',')
}

// Extract other health data from string to string[]
export function extractOtherHealthData(health: string | null | undefined) {
  if (!health) return []
  return health.split(',').filter((item) => item !== '')
}
