import { reactive } from 'vue'
import { IAccountForm } from '@/types/form'
import { useAccount } from '@/composables/account'
import { useAffiliate } from '@/composables/affiliate'
import { INTER_CALL_CODE_OPTIONS } from '@/assets/default'

export function useAccountForm() {
  const { ACCOUNT_ROLE_OPTIONS, getAllRoleOptions } = useAccount()
  const { AFFILIATE_OPTIONS, getAffiliates, setAffiliateOptions } = useAffiliate()

  const fields = reactive<IAccountForm>({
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
      options: AFFILIATE_OPTIONS.value,
      showFilter: true,
      required: true,
      span: 'sm:tw-col-span-6 tw-col-span-12',
    },
    role: {
      dataKey: 'role',
      label: 'title.role',
      type: 'dropdown',
      options: ACCOUNT_ROLE_OPTIONS.value,
      required: true,
      span: 'sm:tw-col-span-6 tw-col-span-12',
    },
  })

  async function init() {
    await getAllRoleOptions()
    fields.role.options = ACCOUNT_ROLE_OPTIONS.value
    const result = await getAffiliates()
    setAffiliateOptions(result)
    fields.affiliate.options = AFFILIATE_OPTIONS.value
  }
  init()

  return { fields }
}
