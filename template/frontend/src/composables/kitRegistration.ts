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
import { storedCustomer, storedParent } from '@/stores/kitRegistration'

export function useKitRegistration() {
  const { getCustomerInfo, formatRegistrationIdentifier } = useCustomer()

  const registration = ref<ITestKitRegistration>(JSON.parse(JSON.stringify(TEST_KIT_REGISTRATION_INIT_STATE)))
  const customer = ref<ICustomerProfile>(JSON.parse(JSON.stringify(CUSTOMER_PROFILE_FORM_INIT_STATE)))
  const parent = ref<IParentProfile | null>(JSON.parse(JSON.stringify(PARENT_PROFILE_FORM_INIT_STATE)))
  const kitPackage = ref<ITestKitPackage>(JSON.parse(JSON.stringify(TEST_KIT_PACKAGE_INIT_STATE)))

  const storedKitRegistration = computed<ITestKitRegistrationStore>(() => ({
    registration: registration.value,
    customer: customer.value,
    parent: parent.value,
    kitPackage: kitPackage.value,
  }))

  const customerIdentifier = computed(() => formatRegistrationIdentifier(customer.value))

  // Get a full/basic customer info and init the store (depends on customer's clientship status)
  async function initCustomerStore(cid: number) {
    const customerInfo = await getCustomerInfo(cid)
    customer.value = customerInfo
    parent.value = customerInfo.parent_profile
  }

  function updateStoredParent(parent: IParentProfile) {
    const clonedParent = JSON.parse(JSON.stringify(parent))
    storedCustomer.value.parent_profile = clonedParent
    storedParent.value = clonedParent
  }

  function clearStoredParent() {
    parent.value = JSON.parse(JSON.stringify(PARENT_PROFILE_FORM_INIT_STATE))
  }

  /**
   * Persistantly store in sessionStorage
   */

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
    registration.value = JSON.parse(JSON.stringify(TEST_KIT_REGISTRATION_INIT_STATE))
    customer.value = JSON.parse(JSON.stringify(CUSTOMER_PROFILE_FORM_INIT_STATE))
    parent.value = JSON.parse(JSON.stringify(PARENT_PROFILE_FORM_INIT_STATE))
    kitPackage.value = JSON.parse(JSON.stringify(TEST_KIT_PACKAGE_INIT_STATE))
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
    updateStoredParent,
    clearRegistrationStoreAndPersist,
    clearStoredParent,
    initCustomerStore,
  }
}
