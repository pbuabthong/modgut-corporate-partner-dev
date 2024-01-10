import { reactive, ref, watch } from 'vue'
import { useI18n } from 'vue-i18n'
import { IAccountProfileForm } from '@/types/form'
import { useAffiliate } from '@/composables/affiliate'

import { useAccount } from '@/composables/account'
import { ACCOUNT_ROLE_INIT_STATE, INTER_CALL_CODE_CHOICES } from '@/assets/default'
import { IAccountRole } from '@/types/data'
import { PARTNER_ROLES, S1_RESERVED_ROLES } from '@/defaults/account'
import { createRoleChoice } from '@/utils/form'
import { IChoice } from '@/types'
import { getSystemRoles } from '@/utils/profile'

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

  // - Disable affiliate and role fields if contains S1 reserved roles
  // - Update affiliate's label depending on role (admin or not)
  watch(roles, (roleType) => {
    const reservedRoles = roleType.filter((role) => S1_RESERVED_ROLES.includes(role.system_role))
    if (reservedRoles.length === 0) return
    // Disable affiliate and role fields
    fields.affiliate.disabled = true
    fields.roles.disabled = true
    // Create reserved group and add to role choices
    const reservedGroup = { groupLabel: 'Reserved', items: [] as IChoice[] }
    reservedRoles.forEach((role) => {
      const roleChoice = createRoleChoice(role)
      reservedGroup.items.push(roleChoice)
    })
    ACCOUNT_ROLE_CHOICES.value.push(reservedGroup)
    // Update affiliate's label
    const partnerRole = roleType.find((role) => PARTNER_ROLES.includes(role.system_role))
    fields.affiliate.label = partnerRole ? 'title.affiliateUnderSupervision' : 'title.affiliate'
  })

  // Watch change in role choices and update field
  watch(
    () => ACCOUNT_ROLE_CHOICES.value,
    (to, from) => {
      fields.roles.groupOptions = ACCOUNT_ROLE_CHOICES.value
      // If `from` has `Reserved` group but `to` does not, add it back
      const fromHasReserved = from.some((group) => group.groupLabel === 'Reserved')
      const toHasReserved = to.some((group) => group.groupLabel === 'Reserved')
      if (fromHasReserved && !toHasReserved) {
        const reservedGroup = from.find((group) => group.groupLabel === 'Reserved')
        if (!reservedGroup) return
        fields.roles.groupOptions.push(reservedGroup)
      }
    }
  )

  return { fields, hasAffiliate, roles }
}
