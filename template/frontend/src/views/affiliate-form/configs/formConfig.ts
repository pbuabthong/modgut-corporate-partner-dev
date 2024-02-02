import { AFFILIATE_TYPE_CHOICES } from '@/assets/default'
import { IAffiliateForm } from '@/types/form'

export const config = {
  name_en: {
    dataKey: 'name_en',
    label: 'title.affiliateNameEN',
    caseConverter: 'apa',
    required: true,
  },
  name_th: {
    dataKey: 'name_th',
    label: 'title.affiliateNameTH',
    helpText: 'instruction.affiliateNameForDisplay',
    required: false,
  },
  location: {
    dataKey: 'location',
    label: 'title.affiliateLocation',
  },
  type: {
    dataKey: 'type',
    label: 'title.type',
    type: 'dropdown',
    options: AFFILIATE_TYPE_CHOICES,
    required: true,
  },
  primary_email: {
    dataKey: 'primary_email',
    label: 'title.email',
    helpText: 'instruction.affiliateEmailForContact',
    required: true,
  },
} as IAffiliateForm
