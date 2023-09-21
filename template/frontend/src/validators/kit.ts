import Joi from 'joi'
import { formatTestKitCode } from '@/utils/kit'

// Validate test kit code should be like 'xxxx-xxxx-xxxx-xxxx'
const testKitCodeValidator = Joi.string()
  .pattern(/^[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}-[a-zA-Z0-9]{4}$/)
  .messages({
    'string.pattern.base': 'validation.invalid.testKitCode',
  })

export function validateTestKitCode(code: string) {
  code = formatTestKitCode(code)
  return testKitCodeValidator.validate(code)
}
