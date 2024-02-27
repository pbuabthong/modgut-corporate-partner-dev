import { IFilters } from '@/types'
import {
  ICustomer,
  ICustomerDT,
  ICustomerExistingDT,
  ICustomerProfile,
  IRelatedAffiliate,
  IRelatedAffiliateDT,
} from '@/types/data'
import { getFullname } from '@/utils/profile'
import axios from 'axios'

export function useCustomer() {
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
    return result.data as ICustomerProfile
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
    })) as ICustomerExistingDT[]
  }

  return {
    getCustomers,
    getCustomerInfo,
    formatCustomerDT,
    formatRelatedAffiliatesDT,
    formatExistingCustomerDT,
  }
}
