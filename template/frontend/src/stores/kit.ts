import { reactive } from 'vue'
import {
  CUSTOMER_PROFILE_FORM_INIT_STATE,
  TEST_KIT_REGISTRATION_INIT_STATE,
} from '@/assets/default'
import { ITestKitRegistrationStore } from '@/types/data'

export const testKitRegistrationStore: ITestKitRegistrationStore = reactive({
  registration: { ...TEST_KIT_REGISTRATION_INIT_STATE },
  customer: { ...CUSTOMER_PROFILE_FORM_INIT_STATE },
})

// Persistantly store the `testKitRegistrationStore` in localStorage
export function storePersist() {
  localStorage.setItem('testKitRegistrationStore', JSON.stringify(testKitRegistrationStore))
}

export function clearPersist() {
  localStorage.removeItem('testKitRegistrationStore')
}

export function getPersist() {
  const store = localStorage.getItem('testKitRegistrationStore')
  if (!store) return
  return JSON.parse(store)
}

export function restore() {
  const store = localStorage.getItem('testKitRegistrationStore')
  if (!store) return
  Object.assign(testKitRegistrationStore, JSON.parse(store))
}
