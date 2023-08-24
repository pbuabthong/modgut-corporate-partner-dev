import { AFFILIATE_OPTIONS } from '@/assets/default'
import { IAffiliateForm } from '@/types/form'
export const config = {
  name: {
    dataKey: 'name',
    label: 'title.affiliateName',
    required: true,
  },
  type: {
    dataKey: 'type',
    label: 'title.type',
    type: 'dropdown',
    options: AFFILIATE_OPTIONS,
    required: true,
  },
  location: {
    dataKey: 'location',
    label: 'title.affiliateLocation',
  },
  email: {
    dataKey: 'email',
    label: 'title.email',
  },
} as IAffiliateForm
