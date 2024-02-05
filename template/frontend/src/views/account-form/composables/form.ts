import { reactive, watch } from 'vue'
import { IAccountForm } from '@/types/form'
import { useAccount } from '@/composables/account'
import { useAffiliate } from '@/composables/affiliate'
import { INTER_CALL_CODE_CHOICES } from '@/assets/default'
import { useI18n } from 'vue-i18n'

export function useAccountForm() {
  const { hasAffiliate, ACCOUNT_ROLE_CHOICES, getAllRoleOptions } = useAccount()
  const { AFFILIATE_OPTIONS, getAffiliates, setAffiliateOptions } = useAffiliate()
  const { t } = useI18n()

  const fields = reactive<IAccountForm>({
    first_name: {
      dataKey: 'first_name',
      label: 'title.first_name',
      required: true,
      span: 'lg:tw-col-span-2 sm:tw-col-span-6 tw-col-span-12',
    },
    middle_name: {
      dataKey: 'middle_name',
      label: 'title.middle_name',
      required: false,
      span: 'lg:tw-col-span-2 sm:tw-col-span-6 tw-col-span-12',
    },
    last_name: {
      dataKey: 'last_name',
      label: 'title.last_name',
      required: true,
      span: 'lg:tw-col-span-2 sm:tw-col-span-6 tw-col-span-12',
    },
    email: {
      dataKey: 'email',
      label: 'title.email',
      required: true,
      span: 'sm:tw-col-span-6 tw-col-span-12',
    },
    inter_call_code: {
      dataKey: 'inter_call_code',
      label: 'title.callCode',
      type: 'dropdown',
      options: INTER_CALL_CODE_CHOICES,
      showFilter: true,
      required: false,
      span: 'lg:tw-col-span-3 sm:tw-col-span-6 tw-col-span-12',
    },
    account_mobile: {
      dataKey: 'account_mobile',
      label: 'title.mobile',
      required: false,
      span: 'lg:tw-col-span-3 sm:tw-col-span-6 tw-col-span-12',
      helpText: t('instruction.mobileWithoutZero'),
    },
    affiliate: {
      dataKey: 'affiliate',
      label: 'title.affiliate',
      type: 'dropdown',
      options: AFFILIATE_OPTIONS.value,
      required: false,
      isI18n: true,
      span: 'sm:tw-col-span-6 tw-col-span-12',
      showFilter: true,
    },
    roles: {
      dataKey: 'roles',
      label: 'title.role',
      type: 'multiSelect',
      groupOptions: ACCOUNT_ROLE_CHOICES.value,
      required: true,
      span: 'sm:tw-col-span-6 tw-col-span-12',
      showFilter: true,
    },
  })

  async function init() {
    await getAllRoleOptions(undefined, true)
    const result = await getAffiliates()
    setAffiliateOptions(result)
  }
  init()

  watch(ACCOUNT_ROLE_CHOICES, () => (fields.roles.groupOptions = ACCOUNT_ROLE_CHOICES.value))

  return { fields, hasAffiliate, AFFILIATE_OPTIONS }
}
