import { IFilters } from '@/types'
import {
  ICustomer,
  ICustomerDT,
  ICustomerExistingDT,
  ICustomerProfile,
  ICustomerAffiliates,
  ICustomerAffiliatesDT,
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

export function formatCustomerAffiliatesDT(customers: ICustomerAffiliates[]) {
  return customers.map((user) => ({
    id: user.id,
    hn: user.hn,
    affiliate: user.affiliate.name,
    location: user.affiliate.location,
    number_of_registered_kit: user.number_of_registered_kit,
    is_active: user.affiliate.is_active,
  })) as ICustomerAffiliatesDT[]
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

export async function getCustomerAffiliatesInfo(id: number) {
  const params = { id }
  const result = await axios.get('/api/customer_account/customer_affiliates', { params })
  return result.data as ICustomerAffiliates[]
}
