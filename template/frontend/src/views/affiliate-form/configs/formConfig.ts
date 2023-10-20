import { AFFILIATE_TYPE_OPTIONS } from '@/assets/default'
import { IAffiliateForm } from '@/types/form'
export const config = {
  name: {
    dataKey: 'name',
    label: 'title.affiliateName',
    required: true,
  },
  location: {
    dataKey: 'location',
    label: 'title.affiliateLocation',
  },
  type: {
    dataKey: 'type',
    label: 'title.type',
    type: 'dropdown',
    options: AFFILIATE_TYPE_OPTIONS,
    required: true,
  },
  primary_email: {
    dataKey: 'primary_email',
    label: 'title.email',
    helpText: 'instruction.affiliateEmailForContact',
    required: true,
  },
} as IAffiliateForm
