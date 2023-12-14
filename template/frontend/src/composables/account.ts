import { ref, watch } from 'vue'
import axios from 'axios'

import { IChoice } from '@/types'
import { IAccount, IAccountDT, IAccountRole, IMaximumAccounts } from '@/types/data'
import { getFullname } from '@/utils/profile'
import { AFFILIATE_ROLES, PARTNER_ROLES, S1_RESERVED_ROLES } from '@/defaults/account'
import { createRoleChoices } from '@/utils/form'

export function useAccount() {
  const hasAffiliate = ref(false)
  const choices = ref<IChoice[]>([]) // All role choices
  const ACCOUNT_ROLE_CHOICES = ref<IChoice[]>([]) // Filtered role choices

  // Watch `hasAffiliate` to filter role choices
  watch(hasAffiliate, () => filterRoleChoices())

  function filterRoleChoices() {
    ACCOUNT_ROLE_CHOICES.value = choices.value.filter((role: IChoice) => {
      if (hasAffiliate.value) return AFFILIATE_ROLES.includes(role.system_role)
      return PARTNER_ROLES.includes(role.system_role)
    })
  }

  async function getAllRoleOptions(affiliateId: string | undefined = undefined, choosable = false) {
    const params = { params: { affiliate_id: affiliateId } }
    const result = await axios.get('/api/staff_account/role', params)
    const roles = result.data.all_roles.filter(
      (role: IAccountRole) => !choosable || !S1_RESERVED_ROLES.includes(role.system_role)
    )
    choices.value = createRoleChoices(roles)
    ACCOUNT_ROLE_CHOICES.value = choices.value
    filterRoleChoices()
  }

  async function getRoleMaximumAccounts(affiliateId: string | undefined = undefined) {
    const params = { params: { affiliate_id: affiliateId } }
    const result = await axios.get('/api/staff_account/max', params)
    return result.data as IMaximumAccounts
  }

  async function getAccountList(
    limit: number = 50,
    affiliate_id: string | null | undefined = undefined
  ) {
    const params = { params: { limit: limit, affiliate_id: affiliate_id } }
    const result = await axios.get('/api/staff_account/list', params)
    return result.data as IAccount[]
  }

  function insertAccountDT(accounts: IAccount[]) {
    const accountDT = accounts.map((account) => {
      return {
        id: account.id,
        fullname: getFullname(account),
        email: account.email,
        inter_call_code: account.inter_call_code,
        account_mobile: account.account_mobile,
        affiliate: account.affiliate?.name,
        location: account.affiliate?.location,
        roles: account.roles,
        is_active: account.is_active,
      }
    })
    return accountDT as IAccountDT[]
  }

  return {
    hasAffiliate,
    ACCOUNT_ROLE_CHOICES,
    getAllRoleOptions,
    getRoleMaximumAccounts,
    getAccountList,
    insertAccountDT,
  }
}
