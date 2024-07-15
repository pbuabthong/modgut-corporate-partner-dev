import { ref } from 'vue'
import axios from 'axios'

import {
  CUSTOMER_PROFILE_FORM_INIT_STATE,
  CUSTOMER_REGISTRATION_STORE_INIT_STATE,
  PARENT_PROFILE_FORM_INIT_STATE,
} from '@/defaults'
import { IFilters } from '@/types'
import {
  ICustomer,
  ICustomerDT,
  ICustomerExistingDT,
  ICustomerPermissionStatus,
  ICustomerProfile,
  ICustomerRegistrationIdentifier,
  IParentProfile,
  IRelatedAffiliate,
  IRelatedAffiliateDT,
} from '@/types/data'

import { useName } from '@/composables/name'
import { getAge } from '@/utils/profile'

export function useCustomer() {
  const { getFullname } = useName()

  const customerProfile = ref<ICustomerProfile>({ ...CUSTOMER_PROFILE_FORM_INIT_STATE })
  const customerRegistrationIdentifier = ref<ICustomerRegistrationIdentifier>({
    ...CUSTOMER_REGISTRATION_STORE_INIT_STATE,
  })

  async function getCustomers(
    filters: IFilters,
    affiliateId: string | null | undefined = undefined,
    includeParent: boolean | null | undefined = undefined
  ) {
    const params = {
      params: {
        limit: filters.limit,
        texts: filters.searches,
        affiliate_id: affiliateId,
        include_parent: includeParent,
      },
    }
    const result = await axios.get('/api/customer_account/list', params)
    return result.data as ICustomer[]
  }

  async function getCustomerInfo(id: number) {
    const params = { id }
    const result = await axios.get('/api/customer_account/info', { params })
    customerProfile.value = result.data as ICustomerProfile
    customerProfile.value.age = getAge(result.data.dob)
    customerRegistrationIdentifier.value = formatRegistrationIdentifier(
      result.data as ICustomerProfile
    )
    return result.data as ICustomerProfile
  }

  async function getCustomerBasicInfo(id: number) {
    const params = { id }
    const result = await axios.get('/api/customer_account/info', { params })
    const identifier = formatRegistrationIdentifier(result.data as ICustomerProfile)
    customerProfile.value = result.data as ICustomerProfile
    customerProfile.value.age = getAge(result.data.dob)
    customerRegistrationIdentifier.value = identifier
    return { identifier, customer: customerProfile.value as ICustomerProfile }
  }

  function clearCustomerProfile() {
    customerProfile.value = { ...CUSTOMER_PROFILE_FORM_INIT_STATE }
    customerRegistrationIdentifier.value = { ...CUSTOMER_REGISTRATION_STORE_INIT_STATE }
  }

  function formatCustomerDT(customers: ICustomer[]) {
    return customers.map((user) => ({
      id: user.id,
      hn: user.hn,
      fullname: getFullname(user),
      affiliate: { id: user.affiliate.id, th: user.affiliate.name_th, en: user.affiliate.name_en },
      location: user.affiliate.location,
      number_of_registered_kit: user.number_of_registered_kit,
      status: user.status,
      parent_id: user.parent_id,
      account_type: user.account_type,
    })) as ICustomerDT[]
  }

  function formatRelatedAffiliatesDT(relatedAffiliates: IRelatedAffiliate[] | undefined) {
    if (!relatedAffiliates) return []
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
      account_type: customer.account_type,
      register_status: customer.register_status,
    })) as ICustomerExistingDT[]
  }

  function formatRegistrationIdentifier(customer: ICustomerProfile) {
    const identifier = {
      hn: customer.hn,
      fullname: getFullname(customer),
      dob: customer.dob,
    } as ICustomerRegistrationIdentifier

    // If customer is adult, return identifier
    if (!customer.parent_profile) return identifier

    // If customer is minor, return identifier with parent info
    return {
      ...identifier,
      parent_identification_card_number: customer.parent_profile.identification_card_number,
      parent_fullname: getFullname(customer.parent_profile, customer.pref_lang),
    }
  }

  function convertCustomerToParentProfile(customer: ICustomerProfile) {
    const parentProfile: IParentProfile = JSON.parse(JSON.stringify(PARENT_PROFILE_FORM_INIT_STATE))
    Object.keys(parentProfile).forEach(
      (key) =>
        (parentProfile[key as keyof IParentProfile] = customer[
          key as keyof ICustomerProfile
        ] as never)
    )
    return parentProfile
  }

  function convertParentToCustomerProfile(parent: IParentProfile) {
    const customerProfile: ICustomerProfile = JSON.parse(
      JSON.stringify(CUSTOMER_PROFILE_FORM_INIT_STATE)
    )
    Object.keys(parent).forEach(
      (key) =>
        (customerProfile[key as keyof ICustomerProfile] = parent[
          key as keyof IParentProfile
        ] as never)
    )
    return customerProfile
  }

  /**
   * Permission and Consent
   */

  async function getPermissionStatus(id: number) {
    const params = { customer_id: id }
    const result = await axios.get('/api/partner-customer/is-permitted', { params })
    return result.data as ICustomerPermissionStatus
  }

  return {
    customerProfile,
    customerRegistrationIdentifier,
    getCustomers,
    getCustomerInfo,
    getCustomerBasicInfo,
    getPermissionStatus,
    clearCustomerProfile,
    formatCustomerDT,
    formatRelatedAffiliatesDT,
    formatExistingCustomerDT,
    formatRegistrationIdentifier,
    convertCustomerToParentProfile,
    convertParentToCustomerProfile,
  }
}
