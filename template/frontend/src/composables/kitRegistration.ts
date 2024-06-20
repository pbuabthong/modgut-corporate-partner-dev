import { computed, ref, watch } from 'vue'
import {
  TEST_KIT_REGISTRATION_INIT_STATE,
  CUSTOMER_PROFILE_FORM_INIT_STATE,
  TEST_KIT_PACKAGE_INIT_STATE,
  PARENT_PROFILE_FORM_INIT_STATE,
} from '@/defaults'
import {
  ICustomerProfile,
  IParentProfile,
  ITestKitPackage,
  ITestKitRegistration,
  ITestKitRegistrationStore,
} from '@/types/data'

import { useCustomer } from '@/composables/customer'

export function useKitRegistration() {
  const { getCustomerBasicInfo, formatRegistrationIdentifier } = useCustomer()

  const registration = ref<ITestKitRegistration>({ ...TEST_KIT_REGISTRATION_INIT_STATE })
  const customer = ref<ICustomerProfile>({ ...CUSTOMER_PROFILE_FORM_INIT_STATE })
  const parent = ref<IParentProfile | null>({ ...PARENT_PROFILE_FORM_INIT_STATE })
  const kitPackage = ref<ITestKitPackage>({ ...TEST_KIT_PACKAGE_INIT_STATE })

  const storedKitRegistration = computed<ITestKitRegistrationStore>(() => ({
    registration: registration.value,
    customer: customer.value,
    parent: parent.value,
    kitPackage: kitPackage.value,
  }))

  const customerIdentifier = computed(() => formatRegistrationIdentifier(customer.value))

  // Persistantly store the `kitRegistrationStore` in sessionStorage
  function storeRegistrationPersist() {
    sessionStorage.setItem('kitRegistrationStore', JSON.stringify(storedKitRegistration.value))
  }

  function loadRegistrationPersist() {
    const store = sessionStorage.getItem('kitRegistrationStore')
    if (!store) return
    const storeData = JSON.parse(store) as ITestKitRegistrationStore
    registration.value = storeData.registration
    customer.value = storeData.customer
    parent.value = storeData.parent
    kitPackage.value = storeData.kitPackage
  }

  function clearRegistrationStoreAndPersist() {
    sessionStorage.removeItem('kitRegistrationStore')
    registration.value = { ...TEST_KIT_REGISTRATION_INIT_STATE }
    customer.value = { ...CUSTOMER_PROFILE_FORM_INIT_STATE }
    parent.value = { ...PARENT_PROFILE_FORM_INIT_STATE }
    kitPackage.value = { ...TEST_KIT_PACKAGE_INIT_STATE }
  }

  async function initCustomerStore(cid: number) {
    const customerInfo = await getCustomerBasicInfo(cid)
    customer.value = customerInfo.customer
    parent.value = customerInfo.customer.parent_profile
  }

  // Auto persist the `kitRegistrationStore` in sessionStorage
  watch(
    () => storedKitRegistration.value,
    () => storeRegistrationPersist(),
    { deep: true }
  )

  return {
    registration,
    customer,
    parent,
    kitPackage,
    storedKitRegistration,
    customerIdentifier,
    storeRegistrationPersist,
    loadRegistrationPersist,
    clearRegistrationStoreAndPersist,
    initCustomerStore,
  }
}
