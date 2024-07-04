import Joi, { ErrorReport } from 'joi'
import axios, { AxiosError } from 'axios'
import dayjs from 'dayjs'

import { getCSRFConfig } from '@/utils/auth'
import { ICustomerProfile, IParentProfile, ProfileType } from '@/types/data'
import { checkValidThaiCitizenId, getAge } from '@/utils/profile'
import nation from '@/assets/json/nation-wo-th.json'

import {
  TITLE_GENDER_MAP,
  PROFILE_RELIGION_CHOICES,
  MOBILE_REGEX,
  ENGLISH_NAME_REGEX,
  THAI_NAME_REGEX,
  RELATION_CHOICES,
} from '@/defaults'

let CUSTOMER_PROFILE_TYPE: ProfileType = 'adult'

export const basicSchema = Joi.object({
  pref_lang: Joi.string().allow('thai', 'english'),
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
  first_name: Joi.alternatives().conditional('pref_lang', {
    is: 'thai',
    then: Joi.string().regex(THAI_NAME_REGEX).required().messages({
      'string.pattern.base': 'validation.format.thaiName',
    }),
    otherwise: Joi.string().regex(ENGLISH_NAME_REGEX).required().messages({
      'string.pattern.base': 'validation.format.englishName',
    }),
  }),
  middle_name: Joi.alternatives().conditional('pref_lang', {
    is: 'thai',
    then: Joi.string().regex(THAI_NAME_REGEX).allow('').messages({
      'string.pattern.base': 'validation.format.thaiName',
    }),
    otherwise: Joi.string().regex(ENGLISH_NAME_REGEX).allow('').messages({
      'string.pattern.base': 'validation.format.englishName',
    }),
  }),
  last_name: Joi.alternatives().conditional('pref_lang', {
    is: 'thai',
    then: Joi.string().regex(THAI_NAME_REGEX).required().messages({
      'string.pattern.base': 'validation.format.thaiName',
    }),
    otherwise: Joi.string().regex(ENGLISH_NAME_REGEX).required().messages({
      'string.pattern.base': 'validation.format.englishName',
    }),
  }),
  inter_call_code: Joi.string().allow('', null),
  mobile: Joi.alternatives().conditional('inter_call_code', {
    is: 'Thailand +66',
    // Thai Calling Code
    then: Joi.string().min(9).max(10).pattern(MOBILE_REGEX).allow('', null).messages({
      'string.min': 'validation.format.thaiMobile',
      'string.max': 'validation.format.thaiMobile',
      'string.pattern.base': 'validation.format.thaiMobile',
    }),
    // Other Calling Code
    otherwise: Joi.string()
      .min(5)
      .max(20)
      .pattern(/^[0-9]{5,20}$/)
      .allow('', null)
      .messages({
        'string.min': 'validation.format.otherMobile',
        'string.max': 'validation.format.otherMobile',
        'string.pattern.base': 'validation.format.otherMobile',
      }),
  }),
}).unknown(true)

export const parentSchema = basicSchema
  .append({
    relation: Joi.string()
      .allow(...RELATION_CHOICES.map((option) => option.value))
      .messages({ 'string.base': 'validation.empty.any' }),
  })
  .unknown(true)
  .messages({ 'string.empty': 'validation.empty.any' })

// Validation schema (except: age_at_reg, bmi, gender)
export const customerSchema = basicSchema
  .append({
    hn: Joi.string()
      .required()
      .pattern(/^[a-zA-Z0-9]{1,32}$/),
    notify_lang: Joi.string().allow('thai', 'english'),
    dob: Joi.date().required().custom(validateAge).messages({
      'date.base': 'validation.empty.any',
      'custom.invalid.age': 'validation.invalid.age',
      'custom.invalid.minorAge': 'validation.invalid.minorAge',
    }),
    religion: Joi.string().allow(
      ...PROFILE_RELIGION_CHOICES.map((option) => option.value),
      '',
      null
    ),
    weight: Joi.number().positive().messages({ 'number.positive': 'validation.number.positive' }),
    height: Joi.number().positive().messages({ 'number.positive': 'validation.number.positive' }),
    // Health Data
    have_underlying_disease: Joi.boolean().required().allow(null).messages({
      'boolean.base': 'validation.empty.any',
    }),
    have_abnormality: Joi.boolean().required().allow(null).messages({
      'boolean.base': 'validation.empty.any',
    }),
    underlying_diseases: Joi.alternatives().conditional('have_underlying_disease', {
      is: true,
      then: Joi.custom(validateHealthData).messages({
        'custom.invalid.healthData': 'validation.invalid.healthData',
      }),
      otherwise: Joi.object().pattern(/^.*$/, Joi.boolean().valid(false)),
    }),
    abnormalities: Joi.alternatives().conditional('have_abnormality', {
      is: true,
      then: Joi.custom(validateHealthData).messages({
        'custom.invalid.healthData': 'validation.invalid.healthData',
      }),
      otherwise: Joi.object().pattern(/^.*$/, Joi.boolean().valid(false)),
    }),
    have_other_abnomalities: Joi.boolean(),
    have_other_underlying_diseases: Joi.boolean(),
    other_underlying_diseases: Joi.alternatives().conditional('have_other_underlying_diseases', {
      is: true,
      then: Joi.string().required().messages({
        'string.base': 'validation.empty.any',
      }),
      otherwise: Joi.string().allow(null),
    }),
    other_abnormalities: Joi.alternatives().conditional('have_other_abnomalities', {
      is: true,
      then: Joi.string().required().messages({
        'string.base': 'validation.empty.any',
      }),
      otherwise: Joi.string().allow(null),
    }),
  })
  .unknown(true)
  .messages({ 'string.empty': 'validation.empty.any' })

const ageMatchRegistrationSchema = Joi.object({
  dob: Joi.date().required().custom(validateAge).messages({
    'date.base': 'validation.empty.any',
    'custom.invalid.age': 'validation.invalid.age',
    'custom.invalid.minorAge': 'validation.invalid.minorAge',
  }),
})

function validateThaiCitizenId(value: string, helpers: Joi.CustomHelpers) {
  const valid = checkValidThaiCitizenId(value)
  if (valid) return true
  return helpers.error('custom.invalid.thaiCitizenId')
}

function validateHealthData(value: { [key: string]: boolean }, helpers: Joi.CustomHelpers) {
  if (!helpers.state.path) return false
  const path = helpers.state.path[0]
  const customer = helpers.state.ancestors[0]
  let haveOther = false
  if (path === 'underlying_diseases') haveOther = customer.have_other_underlying_diseases
  else if (path === 'abnormalities') haveOther = customer.have_other_abnomalities
  // Find any health data with state of true
  const stated = !!Object.values(value).find((state) => state)
  if (stated || haveOther) return true
  return helpers.error('custom.invalid.healthData')
}

function validateAge(value: Date, helpers: Joi.CustomHelpers) {
  const date = dayjs(value).format('YYYY-MM-DD')
  const age = getAge(date)
  if (CUSTOMER_PROFILE_TYPE === 'minor') {
    if (age >= 6 && age <= 17) return true
    return helpers.error('custom.invalid.minorAge')
  } else {
    if (age >= 18) return true
    return helpers.error('custom.invalid.age')
  }
}

export async function validateDuplicateIDCard(identification_card_number: string) {
  async function checkDuplicateIDCard(value: string, helpers: Joi.CustomHelpers) {
    try {
      const body = { identification_card_number: value }
      const result = await axios.post('/api/customer_account/existing', body, getCSRFConfig())
      const matches = result.data as ICustomerProfile[]
      if (matches.length) return helpers.error('custom.invalid.duplicateIDCard')
      return true
    } catch (error) {
      console.error(error)
      return true
    }
  }

  const schema = Joi.string()
    .allow('')
    .custom(checkDuplicateIDCard)
    .messages({ 'custom.invalid.duplicateIDCard': 'error.duplicateIDCard' })
  return (await schema.validateAsync(identification_card_number)) as unknown as
    | boolean
    | ErrorReport
}

export async function validateDuplicateHN(hn: string | null) {
  async function checkDuplicateHN(value: string | null) {
    try {
      await axios.get('/api/partner-customer/check-hn', { params: { hn: value } })
      return true
    } catch (error) {
      if (error instanceof AxiosError) {
        console.error(error.response)
        if (error.response?.data.error) {
          return false
        }
        return true
      }
      console.error(error)
      return true
    }
  }

  const schema = Joi.string()
    .allow('')
    .custom(checkDuplicateHN)
    .messages({ 'custom.invalid.hnIsAlreadyUsed': 'error.hnIsAlreadyUsed' })
  return (await schema.validateAsync(hn)) as unknown as boolean | ErrorReport
}

export function validateAgeMatchRegistration(dob: string, routeName: string) {
  CUSTOMER_PROFILE_TYPE = routeName === 'registerNewMinor' ? 'minor' : 'adult'
  return ageMatchRegistrationSchema.validate({ dob }, { abortEarly: false })
}

export function validateCustomer(customer: ICustomerProfile, isMinor: boolean = false) {
  CUSTOMER_PROFILE_TYPE = isMinor ? 'minor' : 'adult'
  return customerSchema.validate(customer, { abortEarly: false })
}

export function validateParent(parent: IParentProfile, minorPrefLang: string) {
  // Set preferred language to English if parent is not Thai, otherwise use minor's preferred language
  const preferredLanguage = parent.nationality !== 'Thai' ? 'english' : minorPrefLang
  const dataToValidate = { ...parent, pref_lang: preferredLanguage }
  return parentSchema.validate(dataToValidate, { abortEarly: false })
}

export function validateHN(hn: string) {
  const schema = Joi.string()
    .required()
    .pattern(/^[a-zA-Z0-9]{1,32}$/)
  return schema.validate(hn)
}
