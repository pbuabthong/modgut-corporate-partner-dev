import { AFFILIATE_TYPE_CHOICES } from '@/assets/default'
import { IAffiliateForm } from '@/types/form'

export const config = {
  name_en: {
    dataKey: 'name_en',
    label: 'title.affiliateNameEN',
    caseConverter: 'apa',
    badge: '1',
    required: true,
  },
  name_th: {
    dataKey: 'name_th',
    label: 'title.affiliateNameTHOptional',
    helpText: 'instruction.affiliateNameForDisplay',
    badge: '2',
    required: false,
  },
  location: {
    dataKey: 'location',
    label: 'title.affiliateLocation',
    badge: '3',
  },
  type: {
    dataKey: 'type',
    label: 'title.type',
    type: 'dropdown',
    options: AFFILIATE_TYPE_CHOICES,
    isI18n: true,
    required: true,
  },
  primary_email: {
    dataKey: 'primary_email',
    label: 'title.email',
    helpText: 'instruction.affiliateEmailForContact',
    required: true,
  },
} as IAffiliateForm
