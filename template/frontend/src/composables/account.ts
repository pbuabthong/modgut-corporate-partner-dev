import { ref, watch } from 'vue'
import axios from 'axios'

import { IChoice } from '@/types'
import { IAccount, IAccountDT, IAccountRole, IMaximumAccounts } from '@/types/data'
import { getFullname } from '@/utils/profile'
import { HIGH_LEVEL_ROLES, S1_RESERVED_ROLES } from '@/defaults/account'

export function useAccount() {
  const hasAffiliate = ref(false)
  const choices = ref<IChoice[]>([]) // All role choices
  const ACCOUNT_ROLE_CHOICES = ref<IChoice[]>([]) // Filtered role choices

  // Watch `hasAffiliate` to filter role choices
  watch(hasAffiliate, () => filterRoleChoices())

  function filterRoleChoices() {
    if (!hasAffiliate.value) return (ACCOUNT_ROLE_CHOICES.value = choices.value)
    ACCOUNT_ROLE_CHOICES.value = choices.value.filter(
      (role) => !HIGH_LEVEL_ROLES.includes(role.system_role)
    )
  }

  async function getAllRoleOptions(affiliateId: string | undefined = undefined, choosable = false) {
    const params = { params: { affiliate_id: affiliateId } }
    const result = await axios.get('/api/staff_account/role', params)
    const roles = result.data.all_roles.filter(
      (role: IAccountRole) => !choosable || !S1_RESERVED_ROLES.includes(role.system_role)
    )
    choices.value = roles.map((role: IAccountRole) => {
      const label = role.display_role
        ? `${role.display_role} - ${role.system_role}`
        : role.system_role
      return { label, value: role, system_role: role.system_role }
    })
    ACCOUNT_ROLE_CHOICES.value = choices.value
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
        role: account.role,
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
