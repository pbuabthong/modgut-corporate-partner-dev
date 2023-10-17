import { ACCOUNT_ROLE_OPTIONS, INTER_CALL_CODE_OPTIONS } from '@/assets/default'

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
  first_name: {
    dataKey: 'first_name',
    label: 'title.first_name',
    required: true,
    span: 'sm:tw-col-span-2 tw-col-span-12',
  },
  middle_name: {
    dataKey: 'middle_name',
    label: 'title.middle_name',
    required: false,
    span: 'sm:tw-col-span-2 tw-col-span-12',
  },
  last_name: {
    dataKey: 'last_name',
    label: 'title.last_name',
    required: true,
    span: 'sm:tw-col-span-2 tw-col-span-12',
  },
  email: {
    dataKey: 'email',
    label: 'title.email',
    required: false,
    span: 'sm:tw-col-span-6 tw-col-span-12',
  },
  inter_call_code: {
    dataKey: 'inter_call_code',
    label: 'title.callCode',
    type: 'dropdown',
    options: INTER_CALL_CODE_OPTIONS,
    showFilter: true,
    required: false,
    span: 'sm:tw-col-span-3 tw-col-span-12',
  },
  account_mobile: {
    dataKey: 'account_mobile',
    label: 'title.mobile',
    required: false,
    span: 'sm:tw-col-span-3 tw-col-span-12',
  },
  affiliate: {
    dataKey: 'affiliate',
    label: 'title.affiliate',
    type: 'dropdown',
    options: AFFILIATE_OPTIONS,
    showFilter: true,
    required: true,
    span: 'sm:tw-col-span-6 tw-col-span-12',
  },
  role: {
    dataKey: 'role',
    label: 'title.role',
    type: 'dropdown',
    options: ACCOUNT_ROLE_OPTIONS,
    required: true,
    span: 'sm:tw-col-span-6 tw-col-span-12',
  },
} as IAccountForm
