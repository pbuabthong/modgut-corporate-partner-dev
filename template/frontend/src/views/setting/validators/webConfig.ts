import Joi from 'joi'
import { IPartner } from '@/types/data'

export const webConfigSchema = Joi.object({
  B2_noti_recipient_org: Joi.string().valid('main_partner', 'affiliate').required(),
  B2_1_noti_from_modgut_to_partner_email: Joi.alternatives().conditional('B2_noti_recipient_org', {
    is: 'main_partner',
    then: Joi.string()
      .email({ tlds: { allow: false } })
      .required()
      .allow(' ')
      .messages({
        'string.base': 'validation.empty.email',
        'string.empty': 'validation.empty.email',
        'string.email': 'validation.invalid.email',
      }),
    otherwise: Joi.allow(null),
  }),
  B2_2_noti_from_modgut_to_partner_doctor: Joi.boolean().required(),
  B4_1_noti_from_affiliate_to_partner_required: Joi.boolean().required(),
  B4_2_noti_from_affiliate_to_partner_email: Joi.alternatives().conditional(
    'B4_1_noti_from_affiliate_to_partner_required',
    {
      is: true,
      then: Joi.string()
        .email({ tlds: { allow: false } })
        .required()
        .allow(' ')
        .messages({
          'string.base': 'validation.empty.email',
          'string.empty': 'validation.empty.email',
          'string.email': 'validation.invalid.email',
        }),
      otherwise: Joi.allow(null),
    }
  ),
})

export function validateWebConfig(partner: IPartner) {
  const dataForValidation = {
    B2_noti_recipient_org: partner.B2_noti_recipient_org,
    B2_1_noti_from_modgut_to_partner_email: partner.B2_1_noti_from_modgut_to_partner_email,
    B2_2_noti_from_modgut_to_partner_doctor: partner.B2_2_noti_from_modgut_to_partner_doctor,
    B4_1_noti_from_affiliate_to_partner_required:
      partner.B4_1_noti_from_affiliate_to_partner_required,
    B4_2_noti_from_affiliate_to_partner_email: partner.B4_2_noti_from_affiliate_to_partner_email,
  }
  return webConfigSchema.validate(dataForValidation, { abortEarly: false })
}
