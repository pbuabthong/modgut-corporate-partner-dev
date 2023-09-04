import { ACCOUNT_ROLE_OPTIONS } from '@/assets/default'

import { IDropdownOption } from '@/types'
import { IAffiliateIdentifier } from '@/types/data'
import { IAccountForm } from '@/types/form'

// List of affiliates
export const AFFILIATE_OPTIONS: IDropdownOption[] = []
export function setAffiliates(inputList: IAffiliateIdentifier[]) {
  const options = inputList.map((item) => ({ label: item.name, value: item }))
  AFFILIATE_OPTIONS.splice(0, AFFILIATE_OPTIONS.length, ...options)
}

// Config
export const config = {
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
    required: false,
    span: 'tw-col-span-3',
  },
  mobile: {
    dataKey: 'mobile',
    label: 'title.mobile',
    required: false,
    span: 'tw-col-span-3',
  },
  affiliate: {
    dataKey: 'affiliate',
    label: 'title.affiliate',
    type: 'dropdown',
    options: AFFILIATE_OPTIONS,
    showFilter: true,
    required: true,
    span: 'tw-col-span-6',
  },
  role: {
    dataKey: 'role',
    label: 'title.role',
    type: 'dropdown',
    // TODO: Display both system role and display role
    options: ACCOUNT_ROLE_OPTIONS,
    required: true,
    span: 'tw-col-span-6',
  },
} as IAccountForm
