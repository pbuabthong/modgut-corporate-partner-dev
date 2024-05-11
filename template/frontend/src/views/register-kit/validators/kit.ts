import Joi from 'joi'
import { formatHashCode } from '@/utils/kit'
import { ITestKitRegistration } from '@/types/data'

// Validate test kit code should be like 'xxxx-xxxx-xxxx-xxxx'
const hashCodeValidator = Joi.string()
  .pattern(/^[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}$/)
  .messages({
    'string.pattern.base': 'validation.invalid.hashCode',
  })

// Validation schema of test kit registration
const testKitRegistrationSchema = Joi.object({
  hash_code: hashCodeValidator.required(),
  lab_number: Joi.string()
    .required()
    .pattern(/^[a-zA-Z0-9]{1,32}$/)
    .messages({
      'string.pattern.base': 'validation.format.labNumber',
    }),
  doctor_partner_id: Joi.array().items(Joi.string()).allow(null)
    .messages({
      'string.base': 'validation.invalid.doctorPartnerId',
    }),
}).messages({
  'any.required': 'validation.required',
  'string.empty': 'validation.required',
})

export function validateHashCode(code: string) {
  code = formatHashCode(code)
  return hashCodeValidator.validate(code)
}

export function validateKitRegistration(reg: ITestKitRegistration) {
  return testKitRegistrationSchema.validate(reg, { abortEarly: false })
}
