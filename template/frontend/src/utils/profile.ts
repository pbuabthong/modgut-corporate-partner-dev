import { TITLE_GENDER_MAP } from '@/assets/default'
import { NameTitle } from '@/types/data'

interface SeparatedName {
  firstname: string
  middlename: string
  lastname: string
  [key: string]: any
}

export function getFullname(customer: SeparatedName) {
  return `${customer.firstname} ${customer.middlename} ${customer.lastname}`
}

export function getBMI(weight: number, height: number) {
  const bmi = weight / (height / 100) ** 2
  console.log(bmi)
  return parseFloat(bmi.toFixed(2))
}

export function getGender(title: NameTitle) {
  return TITLE_GENDER_MAP[title]
}
