import { reactive } from 'vue'

import { ICustomerRegistrationStore } from '@/types/data'
import { CUSTOMER_REGISTRATION_STORE_INIT_STATE } from '@/assets/default'

import { getFullname } from '@/utils/profile'

import { useCustomer } from '@/composables/customer'

export const customerRegistrationStore: ICustomerRegistrationStore = reactive({
  ...CUSTOMER_REGISTRATION_STORE_INIT_STATE,
})

export async function setPersistCustomer(cid: number | undefined) {
  try {
    if (!cid) return
    const { getCustomerInfo } = useCustomer()
    const result = await getCustomerInfo(cid)
    customerRegistrationStore.id = cid
    customerRegistrationStore.fullname = getFullname(result)
    customerRegistrationStore.hn = result.hn
    localStorage.setItem('customerRegistrationStore', JSON.stringify(customerRegistrationStore))
  } catch (error) {
    console.error(error)
  }
}

export function getPersistCustomer() {
  const store = localStorage.getItem('customerRegistrationStore')
  if (!store) return
  return JSON.parse(store)
}

export function clearPersistCustomer() {
  localStorage.removeItem('customerRegistrationStore')
}
