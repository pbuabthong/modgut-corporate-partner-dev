import { useCustomer } from '@/composables/customer'
const {
  customerProfile,
  customerRegistrationIdentifier,
  getCustomerInfo,
  getCustomerBasicInfo,
  clearCustomerProfile,
} = useCustomer()

export {
  customerProfile as customerStore,
  customerRegistrationIdentifier,
  getCustomerInfo as refreshCustomerStore,
  getCustomerBasicInfo,
  clearCustomerProfile as clearCustomerStore,
}
