import { ref } from 'vue'
import { IAccount, IAccountDT, IAccountRole } from '@/types/data'
import { getFullname } from '@/utils/profile'
import axios from 'axios'
import { IDropdownOption } from '@/types'

export const ACCOUNT_ROLE_OPTIONS = ref<IDropdownOption[]>([])

export async function getAccountList(limit: number = 50, affiliate_id: number | null | undefined) {
  try {
    const params = { params: { limit: limit, affiliate_id: affiliate_id } }
    const result = await axios.get('/api/staff_account/list', params)
    return result.data as IAccount[]
  } catch (error) {
    return []
  }
}

export function insertAccountDT(accounts: IAccount[]) {
  const accountDT = accounts.map((account) => {
    return {
      id: account.id as number,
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

export async function getAllRoleOptions() {
  try {
    const result = await axios.get('/api/staff_account/role')
    ACCOUNT_ROLE_OPTIONS.value = result.data.all_roles.map((role: IAccountRole) => ({
      label: `${role.display_role} - ${role.system_role}`,
      value: role,
    }))
  } catch (error) {
    // TODO: Handle error
    console.error(error)
  }
}
