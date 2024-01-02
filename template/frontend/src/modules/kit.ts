import axios from 'axios'
import { getFullname } from '@/utils/profile'

import {
  ITestKit,
  ITestKitDT,
  ITestKitInfo,
  ITestKitRelatedInfo,
  ITestOrder,
  ITestOrderInfo,
} from '@/types/data'
import { IFilters } from '@/types'

export async function getTestKits(filters: IFilters, cid: number | undefined = undefined) {
  const params = { params: { limit: filters.limit, texts: filters.searches, customer_id: cid } }
  const result = await axios.get('/api/kit/registered/list', params)
  console.log(result.data)
  return result.data as ITestKitDT[]
}

export async function getTestKit(hash_code: string) {
  const params = { params: { hash_code } }
  const result = await axios.get('/api/kit/info', params)
  return result.data as ITestKitRelatedInfo
}

export function insertTestKitDT(kits: ITestKit[]) {
  const testKitDT = kits.map((kit) => {
    return {
      lab_number: kit.lab_number,
      hash_code: kit.hash_code,
      hn: kit.customer?.hn,
      customer: getFullname(kit.customer),
      affiliate: kit.affiliate?.name,
      location: kit.affiliate?.location,
      status: kit.status,
      estimate_date: kit.estimate_date,
      register_date: kit.register_date,
    }
  })
  return testKitDT as ITestKitDT[]
}

export function formatTestKitInfo(kit: ITestKit) {
  return {
    hash_code: kit.hash_code,
    package: kit.test_package,
    doctor_partner: getFullname(kit.doctor_partner),
    affiliate: kit.affiliate.name,
    location: kit.affiliate.location,
    register_date: kit.register_date,
    consent_date: kit.consent.consent_date,
    consent_destination: kit.consent.consent_destination,
    consent_type: kit.consent.type,
    consent_requester: kit.consent.requester,
  } as ITestKitInfo
}

export function formatTestOrder(order: ITestOrder | null, kit: ITestKit) {
  return {
    order_id: order?.order_id,
    lab_number: kit.lab_number,
    received_date: order?.received_date,
    gen_report_date: order?.gen_report_date,
    show_report2partner_date: order?.show_report2partner_date,
  } as ITestOrderInfo
}
