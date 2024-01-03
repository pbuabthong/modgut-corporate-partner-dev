import Joi from 'joi'
import { IAffiliate } from '@/types/data'

// Validation schema
export const affiliateSchema = Joi.object({
  name: Joi.string().required().max(150),
  primary_email: Joi.string().allow('').allow(null)
    .email({ tlds: { allow: false } })
    .messages({
      'string.base': 'ไม่มีช่องทางการติดต่อด้วยอีเมล',
      'string.empty': 'จำเป็นต้องกรอกช่องนี้',
      'string.email': 'กรุณากรอกอีเมลให้ถูกต้อง',
    }),
})
  .unknown(true)
  .messages({ 'string.empty': 'validation.empty.any' })

export function validateAffiliate(affiliate: IAffiliate) {
  return affiliateSchema.validate(affiliate, { abortEarly: false })
}

