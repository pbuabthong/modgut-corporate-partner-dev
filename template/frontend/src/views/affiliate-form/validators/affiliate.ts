import Joi from 'joi'
import { IAffiliate } from '@/types/data'
import { validateAPATitleCase } from '@/utils/string'
import { ALLOW_EMPTY } from '@/utils/form'

// Validation schema
export const affiliateSchema = Joi.object({
  name_en: Joi.string()
    .required()
    .max(150)
    .pattern(/^[A-Za-z0-9 ]*$/)
    .custom(validateAPATitleCase)
    .messages({
      'string.base': 'validation.empty.name',
      'string.empty': 'validation.empty.name',
      'string.max': 'validation.invalid.englishAffiliateOrPartnerName',
      'string.pattern.base': 'validation.invalid.englishAffiliateOrPartnerName',
      'custom.invalid.titleCaseAPA': 'validation.format.titleCaseAPA',
    }),
  name_th: Joi.string()
    .max(150)
    .allow(...ALLOW_EMPTY),
  type: Joi.string().required(),
  primary_email: Joi.string()
    .email({ tlds: { allow: false } })
    .messages({
      'string.base': 'validation.empty.email',
      'string.empty': 'validation.empty.email',
      'string.email': 'validation.invalid.email',
    }),
})
  .unknown(true)
  .messages({ 'string.empty': 'validation.empty.any' })

export function validateAffiliate(affiliate: IAffiliate) {
  return affiliateSchema.validate(affiliate, { abortEarly: false })
}
