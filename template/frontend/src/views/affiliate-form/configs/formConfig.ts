import { AFFILIATE_OPTIONS } from '@/assets/default'
import { IAffiliateForm } from '@/types/form'
export default {
  name: {
    dataKey: 'name',
    label: 'title.affiliateName',
    type: 'default',
    options: [],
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
    type: 'default',
    options: [],
    required: false,
  },
  email: {
    dataKey: 'email',
    label: 'title.email',
    type: 'default',
    options: [],
    required: false,
  },
} as IAffiliateForm
