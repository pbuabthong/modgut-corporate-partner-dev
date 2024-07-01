import { ref } from 'vue'
import axios from 'axios'

import { IFilters, IGroupChoice } from '@/types'
import { IAccount, IAccountDT, IAccountRole, IMaximumAccounts } from '@/types/data'
import { S1_RESERVED_ROLES } from '@/defaults/account'
import { createRoleChoices } from '@/utils/form'

import { useName } from '@/composables/name'

export function useAccount() {
  const { getFullname } = useName()

  const hasAffiliate = ref(false)
  const choices = ref<IGroupChoice[]>([]) // All role choices
  const ACCOUNT_ROLE_CHOICES = ref<IGroupChoice[]>([]) // Filtered role choices

  async function getAllRoleOptions(affiliateId: string | undefined = undefined, choosable = false) {
    const params = { params: { affiliate_id: affiliateId } }
    const result = await axios.get('/api/staff_account/role', params)
    const roles = result.data.all_roles.filter(
      (role: IAccountRole) => !choosable || !S1_RESERVED_ROLES.includes(role.system_role)
    )
    choices.value = createRoleChoices(roles)
    ACCOUNT_ROLE_CHOICES.value = choices.value
  }

  async function getRoleMaximumAccounts(affiliateId: string | undefined = undefined) {
    const params = { params: { affiliate_id: affiliateId } }
    const result = await axios.get('/api/staff_account/max', params)
    return {
      role_limits: result.data.role_limits as IMaximumAccounts,
      role_availables: result.data.role_availables as IMaximumAccounts,
    }
  }

  async function getAccountList(
    filters: IFilters,
    affiliate_id: string | null | undefined = undefined
  ) {
    const params = {
      params: { limit: filters.limit, texts: filters.searches, affiliate_id: affiliate_id },
    }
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
        affiliate: { th: account.affiliate?.name_th, en: account.affiliate?.name_en },
        location: account.affiliate?.location,
        affiliate_id: account.affiliate?.id,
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
