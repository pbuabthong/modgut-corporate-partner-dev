import { IAccountProfileForm } from '@/types/form'

export const config = {
  first_name: {
    dataKey: 'first_name',
    label: 'title.first_name',
    span: 'tw-col-span-4',
  },
  middle_name: {
    dataKey: 'middle_name',
    label: 'title.middle_name',
    span: 'tw-col-span-4',
  },
  last_name: {
    dataKey: 'last_name',
    label: 'title.last_name',
    span: 'tw-col-span-4',
  },
  affiliate: {
    dataKey: 'affiliate',
    label: 'title.affiliate',
    span: 'tw-col-span-4',
  },
  location: {
    dataKey: 'location',
    label: 'title.affiliateLocation',
    span: 'tw-col-span-4',
  },
  role: {
    dataKey: 'role',
    label: 'title.role',
    span: 'tw-col-span-4',
  },
  email: {
    dataKey: 'email',
    label: 'title.email',
    span: 'tw-col-span-6',
  },
  mobile: {
    dataKey: 'mobile',
    label: 'title.mobile',
    span: 'tw-col-span-6',
  },
} as IAccountProfileForm
