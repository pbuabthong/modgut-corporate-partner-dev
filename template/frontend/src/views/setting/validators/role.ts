import Joi from 'joi'

const roleSchema = Joi.string().required().messages({
  'string.empty': 'validation.required',
})

export function validateRoleName(role: string) {
  return roleSchema.validate(role, { abortEarly: false })
}
