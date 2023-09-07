import Joi from 'joi'
import { ICustomerProfile } from '@/types/data'
import { checkValidThaiCitizenId } from '@/utils/profile'
import nation from '@/assets/json/nation-wo-th.json'
import { TITLE_GENDER_MAP, PROFILE_RELIGION_OPTIONS, MOBILE_REGEX } from '@/assets/default'

// Validation schema (except: age, bmi)
export const customerSchema = Joi.object({
  hn: Joi.string().required().max(10),
  nationality: Joi.string()
    .required()
    .allow('Thai', ...nation),
  identification_card_number: Joi.alternatives().conditional('nationality', {
    is: 'Thai',
    // Thai Citizen ID
    then: Joi.string()
      .pattern(/^[0-9]*$/)
      .length(13)
      .custom(validateThaiCitizenId)
      .messages({
        'string.length': 'validation.format.thaiCitizenId',
        'string.pattern.base': 'validation.format.thaiCitizenId',
        'custom.invalid.thaiCitizenId': 'validation.invalid.thaiCitizenId',
      }),
    // Passport Number
    otherwise: Joi.string().min(1).allow(''),
  }),
  title: Joi.string().allow(...Object.keys(TITLE_GENDER_MAP)),
  firstname: Joi.string().required(),
  middlename: Joi.string().allow(''),
  lastname: Joi.string().required(),
  dob: Joi.string().required(),
  gender: Joi.string().allow(...Object.values(TITLE_GENDER_MAP)),
  religion: Joi.string().allow(...PROFILE_RELIGION_OPTIONS.map((option) => option.value)),
  weight: Joi.number().positive().messages({ 'number.positive': 'validation.number.positive' }),
  height: Joi.number().positive().messages({ 'number.positive': 'validation.number.positive' }),
  inter_call_code: Joi.string(),
  mobile: Joi.alternatives().conditional('callcode', {
    is: 'Thailand +66',
    // Thai Calling Code
    then: Joi.string().min(9).max(10).pattern(MOBILE_REGEX).allow('').messages({
      'string.min': 'validation.format.thaiMobile',
      'string.max': 'validation.format.thaiMobile',
      'string.pattern.base': 'validation.format.thaiMobile',
    }),
    // Other Calling Code
    otherwise: Joi.string()
      .min(1)
      .pattern(/^[0-9]\d*$/)
      .allow('')
      .messages({ 'string.pattern.base': 'validation.format.otherMobile' }),
  }),
})
  .unknown(true)
  .messages({ 'string.empty': 'validation.empty.any' })

function validateThaiCitizenId(value: string, helpers: Joi.CustomHelpers) {
  console.log(value)
  const valid = checkValidThaiCitizenId(value)
  if (valid) return true
  return helpers.error('custom.invalid.thaiCitizenId')
}

export function validateCustomer(customer: ICustomerProfile) {
  console.log(customer)
  return customerSchema.validate(customer, { abortEarly: false })
}
