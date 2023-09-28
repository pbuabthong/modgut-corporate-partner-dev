// To be continue
import Joi from 'joi'
import { IAccountProfile } from '@/types/data'
// import nation from '@/assets/json/nation-wo-th.json'
import {
  // TITLE_GENDER_MAP,
  // PROFILE_RELIGION_OPTIONS,
  MOBILE_REGEX,
} from '@/assets/default'

// Validation schema (except: age_at_reg, bmi, gender)
export const accountSchema = Joi.object({
  first_name: Joi.string().required().max(150),
  last_name: Joi.string().required().max(150),
  middle_name: Joi.string().max(150).allow('').allow(null),
  mobile: Joi.string().min(9).max(10).pattern(MOBILE_REGEX).allow('').allow(null).messages({
    'string.min': 'validation.format.thaiMobile',
    'string.max': 'validation.format.thaiMobile',
    'string.pattern.base': 'validation.format.thaiMobile',
  }),
  email: Joi.string().allow('').allow(null)
    .email({ tlds: { allow: false } })
    .messages({
      'string.base': 'ไม่มีช่องทางการติดต่อด้วยอีเมล',
      'string.empty': 'จำเป็นต้องกรอกช่องนี้',
      'string.email': 'กรุณากรอกอีเมลให้ถูกต้อง',
    }),
})
  .unknown(true)
  .messages({ 'string.empty': 'validation.empty.any' })

export function validateAccount(account: IAccountProfile) {
  return accountSchema.validate(account, { abortEarly: false })
}

export function validateAccountProfile(account: IAccountProfile) {
  return accountSchema.validate(account, { abortEarly: false })
}
