import { IUserForm } from '@/types/form'
export default {
  firstname: {
    dataKey: 'firstname',
    label: 'title.firstname',
    required: true,
    span: 'tw-col-span-2',
  },
  middlename: {
    dataKey: 'middlename',
    label: 'title.middlename',
    required: false,
    span: 'tw-col-span-2',
  },
  lastname: {
    dataKey: 'lastname',
    label: 'title.lastname',
    required: true,
    span: 'tw-col-span-2',
  },
  email: {
    dataKey: 'email',
    label: 'title.email',
    required: true,
    span: 'tw-col-span-3',
  },
  tel: {
    dataKey: 'tel',
    label: 'title.tel',
    required: true,
    span: 'tw-col-span-3',
  },
  affiliate: {
    dataKey: 'affiliate',
    label: 'title.affiliate',
    required: true,
    span: 'tw-col-span-6',
  },
  role: {
    dataKey: 'role',
    label: 'title.role',
    required: true,
    span: 'tw-col-span-6',
  },
} as IUserForm
