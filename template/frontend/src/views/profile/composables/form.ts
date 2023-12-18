import { reactive, ref, watch } from 'vue'
import { useI18n } from 'vue-i18n'
import { IAccountProfileForm } from '@/types/form'
import { useAffiliate } from '@/composables/affiliate'

import { useAccount } from '@/composables/account'
import { ACCOUNT_ROLE_INIT_STATE, INTER_CALL_CODE_CHOICES } from '@/assets/default'
import { IAccountRole } from '@/types/data'

export function useProfileForm() {
  const { t } = useI18n()
  const { hasAffiliate, ACCOUNT_ROLE_CHOICES, getAllRoleOptions } = useAccount()
  const { AFFILIATE_OPTIONS, getAffiliates, setAffiliateOptions } = useAffiliate()

  const roles = ref<IAccountRole[]>([{ ...ACCOUNT_ROLE_INIT_STATE }])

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
    email: {
      dataKey: 'email',
      label: 'title.email',
      required: true,
      span: 'sm:tw-col-span-5 tw-col-span-12',
    },
    inter_call_code: {
      dataKey: 'inter_call_code',
      label: 'title.callCode',
      type: 'dropdown',
      options: INTER_CALL_CODE_CHOICES,
      showFilter: true,
      required: false,
      span: 'sm:tw-col-span-3 tw-col-span-12',
    },
    account_mobile: {
      dataKey: 'account_mobile',
      label: 'title.mobile',
      required: false,
      span: 'sm:tw-col-span-4 tw-col-span-12',
      helpText: t('instruction.mobileWithoutZero'),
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
    roles: {
      dataKey: 'roles',
      label: 'title.role',
      type: 'multiSelect',
      groupOptions: ACCOUNT_ROLE_CHOICES.value,
      required: true,
      span: 'sm:tw-col-span-4 tw-col-span-12',
    },
  })

  async function init() {
    await getAllRoleOptions(undefined, true)
    const result = await getAffiliates()
    setAffiliateOptions(result, 'id', true)
    fields.affiliate.options = AFFILIATE_OPTIONS.value
  }
  init()

  // Watch change in role choices and update field
  watch(ACCOUNT_ROLE_CHOICES, () => (fields.roles.groupOptions = ACCOUNT_ROLE_CHOICES.value))

  // TODO: Check if this is still needed
  // Disable affiliate and role fields if contains S1 reserved roles
  // watch(roles, (roleType) => {
  //   if (roleType.system_roles.some((role) => !S1_RESERVED_ROLES.includes(role))) return
  //   fields.affiliate.disabled = true
  //   fields.role.disabled = true
  //   ACCOUNT_ROLE_CHOICES.value.push(createRoleChoice(r)) // add role to choices for display
  // })

  return { fields, hasAffiliate, roles }
}
