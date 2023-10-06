import { IAccountProfileForm } from '@/types/form'
import { ACCOUNT_ROLE_OPTIONS } from '@/assets/default'

import { IDropdownOption } from '@/types'
import { IAffiliateIdentifier } from '@/types/data'
// List of affiliates
export const AFFILIATE_OPTIONS: IDropdownOption[] = []
export function setAffiliates(inputList: IAffiliateIdentifier[]) {
  const options = inputList.map((item) => ({ label: item.name, value: item.name }))
  AFFILIATE_OPTIONS.splice(0, AFFILIATE_OPTIONS.length, ...options)
}

export const config = {
  first_name: {
    dataKey: 'first_name',
    label: 'title.first_name',
    required: true,
    span: 'tw-col-span-4',
  },
  middle_name: {
    dataKey: 'middle_name',
    label: 'title.middle_name',
    required: false,
    span: 'tw-col-span-4',
  },
  last_name: {
    dataKey: 'last_name',
    label: 'title.last_name',
    required: true,
    span: 'tw-col-span-4',
  },
  affiliate: {
    dataKey: 'affiliate',
    label: 'title.affiliate',
    type: 'dropdown',
    options: AFFILIATE_OPTIONS,
    showFilter: true,
    required: true,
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
    type: 'dropdown',
    options: ACCOUNT_ROLE_OPTIONS,
    required: true,
    span: 'tw-col-span-4',
  },
  email: {
    dataKey: 'email',
    label: 'title.email',
    required: false,
    span: 'tw-col-span-5',
  },
  inter_call_code: {
    dataKey: 'inter_call_code',
    label: 'title.callCode',
    required: false,
    span: 'tw-col-span-3',
  },
  account_mobile: {
    dataKey: 'account_mobile',
    label: 'title.mobile',
    required: false,
    span: 'tw-col-span-4',
  },
} as IAccountProfileForm
