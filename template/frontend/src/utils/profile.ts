import dayjs from 'dayjs'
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
