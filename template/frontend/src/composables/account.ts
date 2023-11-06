import { ref } from 'vue'
import axios from 'axios'

import { IChoice } from '@/types'
import { IAccount, IAccountDT, IAccountRole } from '@/types/data'
import { getFullname } from '@/utils/profile'

export function useAccount() {
  const ACCOUNT_ROLE_OPTIONS = ref<IChoice[]>([])

  async function getAllRoleOptions(affiliateId: number | undefined = undefined) {
    const params = { params: { affiliate_id: affiliateId } }
    const result = await axios.get('/api/staff_account/role', params)
    ACCOUNT_ROLE_OPTIONS.value = result.data.all_roles.map((role: IAccountRole) => {
      const label = role.display_role
        ? `${role.display_role} - ${role.system_role}`
        : role.system_role
      return { label, value: role }
    })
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

  return { ACCOUNT_ROLE_OPTIONS, getAllRoleOptions, getAccountList, insertAccountDT }
}
