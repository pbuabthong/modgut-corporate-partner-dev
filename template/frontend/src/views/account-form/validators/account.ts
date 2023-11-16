import Joi from 'joi'
import { IMaximumAccounts } from '@/types/data'
import { MOBILE_REGEX } from '@/assets/default'
import {
  MAXIMUM_ACCOUNTS_INIT_STATE,
  ACCOUNT_ROLE_AFFILIATES,
  ACCOUNT_ROLE_ADMINS,
} from '@/defaults/account'

// Maximum accounts vary by number of added account's roles
const maximumAccounts: IMaximumAccounts = { ...MAXIMUM_ACCOUNTS_INIT_STATE }

export function setMaximumAccounts(setter: any) {
  Object.assign(maximumAccounts, setter)
}

export const accountSchema = Joi.object({
  first_name: Joi.string().required(),
  middle_name: Joi.string().allow('').optional(),
  last_name: Joi.string().required(),
  email: Joi.string()
    .email({ tlds: { allow: false } })
    .required(),
  inter_call_code: Joi.string().allow('').optional(),
  account_mobile: Joi.alternatives().conditional('callcode', {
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
  affiliate: Joi.string().allow('').optional(),
  location: Joi.string().allow('').optional(),
  role: Joi.alternatives()
    .conditional('affiliate', {
      is: Joi.string().required(),
      then: Joi.string()
        .valid(...ACCOUNT_ROLE_AFFILIATES)
        .required()
        .messages({ 'any.only': 'validation.invalid.roleAffiliates' }),
      otherwise: Joi.string()
        .valid(...ACCOUNT_ROLE_ADMINS)
        .required()
        .messages({ 'any.only': 'validation.invalid.roleAdmins' }),
    })
    .custom(validateRole)
    .messages({
      'custom.invalid.maximumAccounts': 'validation.number.maximumAccounts',
    }),
})
  .unknown(true)
  .messages({ 'string.empty': 'validation.empty.any' })

function validateRole(value: string, helpers: Joi.CustomHelpers) {
  const available = maximumAccounts[value as keyof IMaximumAccounts] > 0
  if (available) return true
  return helpers.error('custom.invalid.maximumAccounts')
}
