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
    'string.min': 'validation.format.thaiMobileOrEmail',
    'string.max': 'validation.format.thaiMobileOrEmail',
    'string.pattern.base': 'validation.format.thaiMobileOrEmail',
    'string.empty': 'validation.empty.any',
  })

export function validateDestination(destination: string) {
  if (destination.includes('@')) return email.validate(destination)
  return mobile.validate(destination)
}
