import Joi from 'joi'
import { ConsentChannel } from '@/types'
import { MOBILE_REGEX } from '@/assets/default'

export function validateDestination(
  destination: string,
  channel: ConsentChannel,
  customerId: number
) {
  // Vadidate customer id
  const customerIdValidator = Joi.number().required().messages({
    'number.base': 'error.missingCustomerId',
    'number.empty': 'error.missingCustomerId',
  })
  const validation = customerIdValidator.validate(customerId)
  if (validation.error) return validation
  // Validate destination
  switch (channel) {
    case 'mobile':
      return Joi.string()
        .regex(MOBILE_REGEX)
        .required()
        .messages({
          'string': 'validation.invalid.mobile',
          'string.empty': 'validation.empty.mobile',
        })
        .validate(destination)
    case 'email':
      return Joi.string()
        .email({ tlds: false })
        .required()
        .messages({
          'string.email': 'validation.invalid.email',
          'string.empty': 'validation.empty.email',
        })
        .validate(destination)
  }
}
