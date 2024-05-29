import { reactive } from 'vue'
import {
  CUSTOMER_PROFILE_FORM_INIT_STATE,
  TEST_KIT_REGISTRATION_INIT_STATE,
  TEST_KIT_PACKAGE_INIT_STATE
} from '@/assets/default'
import { ITestKitRegistrationStore } from '@/types/data'

export const registrationStore: ITestKitRegistrationStore = reactive({
  registration: { ...TEST_KIT_REGISTRATION_INIT_STATE },
  customer: { ...CUSTOMER_PROFILE_FORM_INIT_STATE },
  parent: { ...CUSTOMER_PROFILE_FORM_INIT_STATE },
  kit_package: { ...TEST_KIT_PACKAGE_INIT_STATE },
})

// Persistantly store the `registrationStore` in sessionStorage
export function storeRegistrationPersist() {
  sessionStorage.setItem('registrationStore', JSON.stringify(registrationStore))
}

export function clearRegistrationStoreAndPersist() {
  sessionStorage.removeItem('registrationStore')
  registrationStore.registration = { ...TEST_KIT_REGISTRATION_INIT_STATE }
  registrationStore.customer = { ...CUSTOMER_PROFILE_FORM_INIT_STATE }
  registrationStore.parent = { ...CUSTOMER_PROFILE_FORM_INIT_STATE }
  registrationStore.kit_package = { ...TEST_KIT_PACKAGE_INIT_STATE }
}

export function getRegistrationPersist() {
  const store = sessionStorage.getItem('registrationStore')
  if (!store) return
  return JSON.parse(store) as ITestKitRegistrationStore
}

export function restoreRegistrationStore() {
  const store = sessionStorage.getItem('registrationStore')
  if (!store) return
  Object.assign(registrationStore, JSON.parse(store))
}
