import { useCustomer } from '@/composables/customer'
const { customerProfile, customerRegistrationIdentifier, getCustomerInfo, clearCustomerProfile } = useCustomer()

export {
  customerProfile as customerStore,
  customerRegistrationIdentifier,
  getCustomerInfo as refreshCustomerStore,
  clearCustomerProfile as clearCustomerStore,
}
