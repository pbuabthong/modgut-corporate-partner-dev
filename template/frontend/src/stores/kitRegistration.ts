import { useKitRegistration } from '@/composables/kitRegistration'

const {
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
} = useKitRegistration()

// Load data from persist once the store is created
loadRegistrationPersist()

export {
  registration as storedRegistration,
  customer as storedCustomer,
  parent as storedParent,
  kitPackage as storedKitPackage,
  storedKitRegistration,
  customerIdentifier as storedCustomerIdentifier,
  storeRegistrationPersist,
  loadRegistrationPersist,
  updateStoredParent,
  clearRegistrationStoreAndPersist,
  clearStoredParent,
  initCustomerStore,
}
