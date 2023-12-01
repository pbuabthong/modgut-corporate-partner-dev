import Joi from 'joi'

const email = Joi.string()
  .email({ tlds: { allow: false } })
  .messages({
    'string.base': 'validation.empty.any',
    'string.email': 'validation.format.email',
  })

const mobile = Joi.string()
  .min(9)
  .max(10)
  .pattern(/^[0-9]\d*$/)
  .messages({
    'string.min': 'validation.format.thaiMobile',
    'string.max': 'validation.format.thaiMobile',
    'string.pattern.base': 'validation.format.thaiMobile',
    'string.empty': 'validation.empty.any',
  })

export function validateIdentifier(identifier: string) {
  if (identifier.includes('@')) return email.validate(identifier)
  return mobile.validate(identifier)
}
