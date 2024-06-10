import { CUSTOMER_PROFILE_FORM_INIT_STATE } from '@/defaults'
import { IFilters } from '@/types'
import {
  ICustomer,
  ICustomerDT,
  ICustomerExistingDT,
  ICustomerProfile,
  ICustomerRegistrationIdentifier,
  IRelatedAffiliate,
  IRelatedAffiliateDT,
  IParentRegistrationIdentifier
} from '@/types/data'
import { getFullname, getTitleI18N } from '@/utils/profile'
import { formatDate } from '@/utils/date'
import axios from 'axios'
import { computed, ref } from 'vue'

export function useCustomer() {
  const customerProfile = ref<ICustomerProfile>({ ...CUSTOMER_PROFILE_FORM_INIT_STATE })
  const parentProfile = ref<ICustomerProfile>({ ...CUSTOMER_PROFILE_FORM_INIT_STATE })

  const customerRegistrationIdentifier = computed<ICustomerRegistrationIdentifier>(() => ({
    id: customerProfile.value.id,
    title18N: customerProfile.value.id && getTitleI18N(customerProfile.value) || '',
    fullname: customerProfile.value.id && getFullname(customerProfile.value) || '',
    hn: customerProfile.value.hn,
    dob: customerProfile.value.dob && formatDate(customerProfile.value.dob) || '',
    parent: parentRegistrationIdentifier.value
  }));

  const parentRegistrationIdentifier = computed<IParentRegistrationIdentifier>(() => ({
    id: parentProfile.value.id,
    title18N: parentProfile.value.id && getTitleI18N(parentProfile.value) || '',
    fullname: parentProfile.value.id && getFullname(parentProfile.value) || '',
    hn: parentProfile.value.hn,
    dob: parentProfile.value.dob && formatDate(parentProfile.value.dob) || '',
  }));

  async function getCustomers(
    filters: IFilters,
    affiliateId: string | null | undefined = undefined
  ) {
    const params = {
      params: { limit: filters.limit, texts: filters.searches, affiliate_id: affiliateId },
    }
    const result = await axios.get('/api/customer_account/list', params)
    return result.data as ICustomer[]
  }

  async function getCustomerInfo(id: number) {
    const params = { id }
    const result = await axios.get('/api/customer_account/info', { params })
    customerProfile.value = result.data as ICustomerProfile

    // if (customerProfile.value.parent_id) {
    //   getParentInfo(customerProfile.value.parent_id)
    // }

    return result.data as ICustomerProfile
  }

  async function getParentInfo(id: number) {
    const params = { id }
    const result = await axios.get('/api/customer_account/info', { params })
    parentProfile.value = result.data as ICustomerProfile

    return result.data as ICustomerProfile
  }

  function clearCustomerProfile() {
    customerProfile.value = { ...CUSTOMER_PROFILE_FORM_INIT_STATE }
    parentProfile.value = { ...CUSTOMER_PROFILE_FORM_INIT_STATE }
  }

  function formatCustomerDT(customers: ICustomer[]) {
    return customers.map((user) => ({
      id: user.id,
      hn: user.hn,
      fullname: getFullname(user),
      affiliate: { th: user.affiliate.name_th, en: user.affiliate.name_en },
      location: user.affiliate.location,
      number_of_registered_kit: user.number_of_registered_kit,
      status: user.status,
    })) as ICustomerDT[]
  }

  function formatRelatedAffiliatesDT(relatedAffiliates: IRelatedAffiliate[]) {
    return relatedAffiliates.map((related) => ({
      hn: related.hn,
      affiliate: { th: related.affiliate.name_th, en: related.affiliate.name_en },
      location: related.affiliate.location,
      number_of_registered_kit: related.number_of_registered_kit,
      is_active: related.affiliate.is_active,
    })) as IRelatedAffiliateDT[]
  }

  function formatExistingCustomerDT(customers: ICustomer[]) {
    return customers.map((customer) => ({
      id: customer.id,
      hn: customer.hn,
      fullname: getFullname(customer),
      affiliate: { th: customer.affiliate.name_th, en: customer.affiliate.name_en },
      location: customer.affiliate.location,
      number_of_registered_kit: customer.number_of_registered_kit,
      status: customer.status,
      account_type: customer.account_type
    })) as ICustomerExistingDT[]
  }

  return {
    customerProfile,
    customerRegistrationIdentifier,
    parentRegistrationIdentifier,
    getCustomers,
    getCustomerInfo,
    getParentInfo,
    clearCustomerProfile,
    formatCustomerDT,
    formatRelatedAffiliatesDT,
    formatExistingCustomerDT,
  }
}
