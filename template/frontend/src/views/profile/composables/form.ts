import { reactive, watch } from 'vue'
import { useRoute } from 'vue-router'
import { IAccountProfileForm } from '@/types/form'
import { useAffiliate } from '@/composables/affiliate'

import { useAccount } from '@/composables/account'

export function useProfileForm() {
  const { hasAffiliate, ACCOUNT_ROLE_CHOICES, getAllRoleOptions } = useAccount()
  const { AFFILIATE_OPTIONS, getAffiliates, setAffiliateOptions } = useAffiliate()
  const route = useRoute()

  const fields = reactive<IAccountProfileForm>({
    first_name: {
      dataKey: 'first_name',
      label: 'title.first_name',
      required: true,
      span: 'sm:tw-col-span-4 tw-col-span-12',
    },
    middle_name: {
      dataKey: 'middle_name',
      label: 'title.middle_name',
      required: false,
      span: 'sm:tw-col-span-4 tw-col-span-12',
    },
    last_name: {
      dataKey: 'last_name',
      label: 'title.last_name',
      required: true,
      span: 'sm:tw-col-span-4 tw-col-span-12',
    },
    affiliate: {
      dataKey: 'affiliate',
      label: 'title.affiliate',
      type: 'dropdown',
      options: AFFILIATE_OPTIONS.value,
      showFilter: true,
      required: false,
      span: 'sm:tw-col-span-8 tw-col-span-12',
    },
    role: {
      dataKey: 'role',
      label: 'title.role',
      type: 'dropdown',
      options: ACCOUNT_ROLE_CHOICES.value,
      required: true,
      span: 'sm:tw-col-span-4 tw-col-span-12',
    },
    email: {
      dataKey: 'email',
      label: 'title.email',
      required: true,
      span: 'sm:tw-col-span-5 tw-col-span-12',
    },
    inter_call_code: {
      dataKey: 'inter_call_code',
      label: 'title.callCode',
      required: false,
      span: 'sm:tw-col-span-3 tw-col-span-12',
    },
    account_mobile: {
      dataKey: 'account_mobile',
      label: 'title.mobile',
      required: false,
      span: 'sm:tw-col-span-4 tw-col-span-12',
    },
  })

  async function init() {
    const choosableRoles = ['editAccount', 'editProfile'].includes(route.name as string)
    await getAllRoleOptions(undefined, choosableRoles)
    const result = await getAffiliates()
    setAffiliateOptions(result, 'id', true)
    fields.affiliate.options = AFFILIATE_OPTIONS.value
  }
  init()

  watch(ACCOUNT_ROLE_CHOICES, () => (fields.role.options = ACCOUNT_ROLE_CHOICES.value))

  return { fields, hasAffiliate }
}
