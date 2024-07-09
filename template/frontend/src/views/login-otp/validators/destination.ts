import Joi from 'joi'

const email = Joi.string()
  .email({ tlds: { allow: false } })
  .messages({
    'string.base': 'validation.empty.any',
    'string.email': 'validation.invalid.email',
  })

export function validateDestination(destination: string) {
  return email.validate(destination)
}
