import { IAccountProfileForm } from '@/types/form'

export const config = {
  firstname: {
    dataKey: 'firstname',
    label: 'title.firstname',
    span: 'tw-col-span-4',
  },
  middlename: {
    dataKey: 'middlename',
    label: 'title.middlename',
    span: 'tw-col-span-4',
  },
  lastname: {
    dataKey: 'lastname',
    label: 'title.lastname',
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
