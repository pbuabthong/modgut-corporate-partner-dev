import Joi from 'joi'
import { IAccount, IAccountProfile, IMaximumAccounts } from '@/types/data'
import { MOBILE_REGEX } from '@/assets/default'
import { MAXIMUM_ACCOUNTS_INIT_STATE } from '@/defaults/account'
import { ALLOW_EMPTY } from '@/utils/validator'
import { getSystemRoles } from '@/utils/profile'

// Maximum accounts vary by number of added account's roles
const maximumAccounts: IMaximumAccounts = { ...MAXIMUM_ACCOUNTS_INIT_STATE }

export function setMaximumAccounts(setter: any) {
  Object.assign(maximumAccounts, setter)
}

export const accountSchema = Joi.object({
  first_name: Joi.string().required(),
  middle_name: Joi.string()
    .allow(...ALLOW_EMPTY)
    .optional(),
  last_name: Joi.string().required(),
  email: Joi.string()
    .email({ tlds: { allow: false } })
    .required()
    .messages({ 'string.base': 'validation.empty.any' }),
  inter_call_code: Joi.string()
    .allow(...ALLOW_EMPTY)
    .optional(),
  account_mobile: Joi.alternatives().conditional('callcode', {
    is: 'Thailand +66',
    // Thai Calling Code
    then: Joi.string()
      .min(9)
      .max(10)
      .pattern(MOBILE_REGEX)
      .allow(...ALLOW_EMPTY)
      .messages({
        'string.min': 'validation.format.thaiMobile',
        'string.max': 'validation.format.thaiMobile',
        'string.pattern.base': 'validation.format.thaiMobile',
      }),
    // Other Calling Code
    otherwise: Joi.string()
      .min(1)
      .pattern(/^[0-9]\d*$/)
      .allow(...ALLOW_EMPTY)
      .messages({
        'string.pattern.base': 'validation.format.otherMobile',
      }),
  }),
  affiliate: Joi.string().allow('').optional(),
  location: Joi.string()
    .allow(...ALLOW_EMPTY)
    .optional(),
  roles: Joi.custom(validateRole).messages({
    'custom.invalid.maximumAccounts': 'validation.number.maximumAccounts',
  }),
})
  .unknown(true)
  .messages({ 'string.empty': 'validation.empty.any' })

function validateRole(value: string[], helpers: Joi.CustomHelpers) {
  let available = true
  value.forEach((role) => {
    if (!available) return
    if (maximumAccounts && maximumAccounts[role as keyof IMaximumAccounts]) available = true
    else available = false
  })
  return available || helpers.error('custom.invalid.maximumAccounts')
}

export function validateAccount(account: IAccount, availableAccounts: IMaximumAccounts) {
  setMaximumAccounts(availableAccounts)
  const dataForValidation = {
    ...account,
    roles: getSystemRoles(account),
    affiliate: account.affiliate?.id,
  }
  return accountSchema.validate(dataForValidation, { abortEarly: false })
}

export function validateAccountProfile(
  account: IAccountProfile,
  availableAccounts: IMaximumAccounts
) {
  setMaximumAccounts(availableAccounts)
  const dataForValidation = {
    ...account,
    roles: getSystemRoles(account),
    affiliate: account.affiliate,
  }
  return accountSchema.validate(dataForValidation, { abortEarly: false })
}
