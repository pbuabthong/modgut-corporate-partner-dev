import { IFilters } from '@/types'
import {
  ICustomer,
  ICustomerDT,
  ICustomerExistingDT,
  ICustomerProfile,
  IRelatedAffiliate,
  IRelatedAffiliateDT
} from '@/types/data'
import { getFullname } from '@/utils/profile'
import axios from 'axios'

export async function getCustomers(
  filters: IFilters,
  affiliateId: string | null | undefined = undefined
) {
  const params = {
    params: { limit: filters.limit, texts: filters.searches, affiliate_id: affiliateId },
  }
  const result = await axios.get('/api/customer_account/list', params)
  return result.data as ICustomer[]
}

export function formatCustomerDT(customers: ICustomer[]) {
  return customers.map((user) => ({
    id: user.id,
    hn: user.hn,
    fullname: getFullname(user),
    affiliate: user.affiliate.name,
    location: user.affiliate.location,
    number_of_registered_kit: user.number_of_registered_kit,
    status: user.status,
  })) as ICustomerDT[]
}

export function formatRelatedAffiliatesDT(affiliates: IRelatedAffiliate[]) {
  return affiliates.map((aff) => ({
    hn: aff.hn,
    affiliate: aff.affiliate.name,
    location: aff.affiliate.location,
    number_of_registered_kit: aff.number_of_registered_kit,
    is_active: aff.affiliate.is_active,
  })) as IRelatedAffiliateDT[]
}

export function formatExistingCustomerDT(customers: ICustomer[]) {
  return customers.map((customer) => ({
    id: customer.id,
    hn: customer.hn,
    fullname: getFullname(customer),
    affiliate: customer.affiliate.name,
    location: customer.affiliate.location,
    number_of_registered_kit: customer.number_of_registered_kit,
    status: customer.status,
  })) as ICustomerExistingDT[]
}

export async function getCustomerInfo(id: number) {
  const params = { id }
  const result = await axios.get('/api/customer_account/info', { params })
  return result.data as ICustomerProfile
}