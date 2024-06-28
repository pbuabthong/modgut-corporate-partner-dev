import Joi from 'joi'
import { IAccount, IAccountProfile, IMaximumAccounts } from '@/types/data'
import { MOBILE_REGEX } from '@/defaults'
import { AFFILIATE_ROLES, MAXIMUM_ACCOUNTS_INIT_STATE, S1_RESERVED_ROLES } from '@/defaults/account'
import { ALLOW_EMPTY } from '@/utils/form'
import { getSystemRoles } from '@/utils/profile'

// Maximum accounts vary by number of added account's roles
const maximumAccounts: IMaximumAccounts = { ...MAXIMUM_ACCOUNTS_INIT_STATE }

// Set a system role to validate
let specificSystemRole: string | undefined

export function setMaximumAccounts(setter: any) {
  Object.assign(maximumAccounts, setter)
}

const accountSchema = Joi.object({
  first_name: Joi.string().required(),
  middle_name: Joi.string()
    .allow(...ALLOW_EMPTY)
    .optional(),
  last_name: Joi.string().required(),
  email: Joi.string()
    .email({ tlds: { allow: false } })
    .required()
    .messages({
      'string.base': 'validation.empty.any',
      'string.email': 'validation.invalid.email',
    }),
  inter_call_code: Joi.string()
    .allow(...ALLOW_EMPTY)
    .optional(),
  account_mobile: Joi.alternatives().conditional('inter_call_code', {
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
      .min(5)
      .max(20)
      .pattern(/^[0-9]{5,20}$/)
      .allow(...ALLOW_EMPTY)
      .messages({
        'string.min': 'validation.format.otherMobile',
        'string.max': 'validation.format.otherMobile',
        'string.pattern.base': 'validation.format.otherMobile',
      }),
  }),
  affiliate: Joi.custom(validateRequiredAffiliate).messages({
    'custom.invalid.requiredAffiliate': 'validation.invalid.requiredAffiliate',
  }),
  roles: Joi.custom(validateRole).messages({
    'custom.invalid.maximumAccounts': 'validation.number.maximumAccounts',
    'custom.invalid.empty': 'validation.empty.any',
    'custom.invalid.role.Admin': 'validation.invalid.role.Admin',
    'custom.invalid.role.Site Admin': 'validation.invalid.role.Site Admin',
    'custom.invalid.role.Nurse': 'validation.invalid.role.Nurse',
    'custom.invalid.role.Doctor': 'validation.invalid.role.Doctor',
  }),
})
  .unknown(true)
  .messages({ 'string.empty': 'validation.empty.any' })

const accountProfileSchema = accountSchema.append({
  location: Joi.string()
    .allow(...ALLOW_EMPTY)
    .optional(),
})

const accountBatchSchema = Joi.object({
  emails: Joi.array().unique().messages({
    'array.unique': 'validation.invalid.uniqueEmail',
  }),
  account_mobile: Joi.array().unique().messages({
    'array.unique': 'validation.invalid.uniqueMobile',
  }),
})

function validateRole(value: string[], helpers: Joi.CustomHelpers) {

  // Check no role selected
  if (!value.length) return helpers.error('custom.invalid.empty')

  // Check matching specific system role
  if (specificSystemRole && !value.includes(specificSystemRole))
    return helpers.error(`custom.invalid.role.${specificSystemRole}`)

  // If account has affiliate role and affiliate doesn't selected yet, skip maximum accounts validation
  const data = helpers.state.ancestors[0]
  const affiliate = data?.affiliate as string
  const hasAffiliateRole = value.some((role) => AFFILIATE_ROLES.includes(role))
  if (!affiliate && hasAffiliateRole) return value
  // Check maximum accounts
  let available = true
  value.forEach((role) => {
    if (!available || S1_RESERVED_ROLES.includes(role)) return
    if (!maximumAccounts) return
    const maximumAccount = maximumAccounts[role as keyof IMaximumAccounts]
    if (maximumAccount !== undefined && maximumAccount > 0) available = true
    else available = false
  })
  return available ? value : helpers.error('custom.invalid.maximumAccounts')
}

// Validate required affiliate from string ID
function validateRequiredAffiliate(value: string, helpers: Joi.CustomHelpers) {
  const data = helpers.state.ancestors[0]
  const roles = data?.roles as string[]
  const hasAffiliateRole = roles.some((role) => AFFILIATE_ROLES.includes(role))
  if (hasAffiliateRole && !value) return helpers.error('custom.invalid.requiredAffiliate')
  return value
}

// --------------------------------------------------------------------------------------------

export function validateAccount(
  account: IAccount,
  availableAccounts: IMaximumAccounts,
  specificRole: string | undefined = undefined
) {
  specificSystemRole = specificRole
  setMaximumAccounts(availableAccounts)
  const dataForValidation = {
    ...account,
    affiliate: account.affiliate?.id || null,
    roles: getSystemRoles(account),
  }
  const validation = accountSchema.validate(dataForValidation, { abortEarly: false })
  specificSystemRole = undefined
  return validation
}

export function validateAccountProfile(
  account: IAccountProfile,
  availableAccounts: IMaximumAccounts
) {
  setMaximumAccounts(availableAccounts)
  const dataForValidation = {
    ...account,
    affiliate: account.affiliate || null,
    roles: getSystemRoles(account),
  }
  return accountProfileSchema.validate(dataForValidation, { abortEarly: false })
}

export function validateAccountBatch(accounts: IAccount[]) {
  const identifiers = {
    emails: accounts.map((account) => account.email).filter((email) => email),
    account_mobile: accounts.map((account) => account.account_mobile).filter((mobile) => mobile),
  }
  return accountBatchSchema.validate(identifiers, { abortEarly: false })
}
