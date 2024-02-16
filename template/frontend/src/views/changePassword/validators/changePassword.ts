import Joi from 'joi'
import { IPassword } from '@/types/data'

export const changePasswordSchema = Joi.object({
  current_password: Joi.string().required().messages({
    'any.required': 'validation.empty.currentPassword', // Custom message for required field
    'string.empty': 'validation.empty.currentPassword', // Custom message for empty string
  }),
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

export function validateChangePassword(password: IPassword) {
  return changePasswordSchema.validate(password, { abortEarly: false })
}
