import Joi from 'joi'
import { IPassword } from '@/types/data'

export const newPasswordSchema = Joi.object({
  new_password: Joi.string()
    .min(8)
    .regex(/^(?=\S*[a-z])(?=\S*[A-Z])/)
    .pattern(/[0-9]/, { name: 'number' })
    .messages({
      'string.empty': 'validation.empty.newPassword',
      'string.min': 'validation.format.newPasswordLength',
      'string.pattern.base': 'validation.format.newPasswordLetter',
      'string.pattern.name': 'validation.format.newPasswordNumber',
    }),
  confirm_new_password: Joi.string().required().equal(Joi.ref('new_password')).messages({
    'any.required': 'validation.empty.confirmPassword',
    'string.empty': 'validation.empty.confirmPassword',
    'any.only': 'validation.invalid.confirmPassword',
  }),
})

export const initPasswordSchema = newPasswordSchema.append({
  // No need to validate current password for init password
  current_password: Joi.any(),
})

export const changePasswordSchema = newPasswordSchema.append({
  current_password: Joi.string().required().messages({
    'any.required': 'validation.empty.currentPassword', // Custom message for required field
    'string.empty': 'validation.empty.currentPassword', // Custom message for empty string
  }),
})

export function validateChangePassword(password: IPassword, isInit: boolean = false) {
  return isInit
    ? initPasswordSchema.validate(password, { abortEarly: false })
    : changePasswordSchema.validate(password, { abortEarly: false })
}
