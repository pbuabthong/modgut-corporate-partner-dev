import { useCustomer } from '@/composables/customer'
const { customerProfile, customerRegistrationIdentifier, parentRegistrationIdentifier, getCustomerInfo, clearCustomerProfile } = useCustomer()

export {
  customerProfile as customerStore,
  customerRegistrationIdentifier,
  parentRegistrationIdentifier,
  getCustomerInfo as refreshCustomerStore,
  clearCustomerProfile as clearCustomerStore,
}
