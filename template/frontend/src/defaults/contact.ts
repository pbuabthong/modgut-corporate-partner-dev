import { IChoice } from "@/types"

import INTER_CALL_CODE_LIST from "@/assets/json/callcode.json"

export const EMAIL_PLACEHOLDER = 'example@email.com'

export const MOBILE_MASK = '999999999?9'
export const MOBILE_PLACEHOLDER = '0XX XXX XXXX'
export const MOBILE_REGEX = /^[0-9]{9,10}$/

export const INTER_CALL_CODE_CHOICES: IChoice[] = INTER_CALL_CODE_LIST.map((code) => ({
  label: code,
  value: code,
}))

