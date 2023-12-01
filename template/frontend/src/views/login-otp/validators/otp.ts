import Joi from 'joi'

const otp = Joi.string()
  .length(6)
  .pattern(/^[0-9]\d*$/)
  .messages({
    'string.length': 'validation.format.otp',
    'string.pattern.base': 'validation.format.otp',
    'string.empty': 'validation.empty.any',
  })

export function validateOTPToken(otpCode: string) {
  return otp.validate(otpCode)
}
