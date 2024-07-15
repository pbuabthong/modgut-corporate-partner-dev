import axios from 'axios'

import {
  ICustomerProfile,
  ITestKit,
  ITestKitAffiliateInfo,
  ITestKitDT,
  ITestKitInfo,
  ITestKitRelatedInfo,
  ITestOrder,
  ITestOrderInfo,
} from '@/types/data'
import { IFilters } from '@/types'

import { useName } from './name'

export function useKit() {
  const { getFullname } = useName()

  async function getTestKits(filters: IFilters, cid: number | undefined = undefined) {
    const params = { params: { limit: filters.limit, texts: filters.searches, customer_id: cid } }
    const result = await axios.get('/api/kit/registered/list', params)
    return result.data as ITestKitDT[]
  }

  async function getTestKit(hash_code: string) {
    const params = { params: { hash_code } }
    const result = await axios.get('/api/kit/info', params)
    return result.data as ITestKitRelatedInfo
  }

  function formatTestKitInfo(kit: ITestKit) {
    return {
      hash_code: kit.hash_code,
      test_package: kit.test_package,
      doctor_partner: getFullname(kit.doctor_partner),
      affiliate: { th: kit.affiliate.name_th, en: kit.affiliate.name_en },
      location: kit.affiliate.location,
      register_date: kit.register_date,
      consent_date: kit.consent.consent_date,
      consent_destination: kit.consent.consent_destination,
      consent_method: kit.consent.consent_method,
      consent_requester: kit.consent.consent_requester,
      status: kit.status,
      partner_report_status: kit.partner_report_status,
      lab_number: kit.lab_number,
      consent_type: kit.consent.consent_type,
      consent_provider: kit.consent.consent_provider,
    } as ITestKitInfo
  }

  function formatTestKitAffiliateInfo(kit: ITestKit, customer: ICustomerProfile) {
    return {
      hn: customer.hn,
      affiliate: { th: kit.affiliate.name_th, en: kit.affiliate.name_en },
      location: kit.affiliate.location,
    } as ITestKitAffiliateInfo
  }

  function formatTestOrder(order: ITestOrder | null, kit: ITestKit) {
    return {
      order_id: order?.order_id,
      lab_number: kit.lab_number,
      received_date: order?.received_date,
      gen_report_date: order?.gen_report_date,
      show_report2partner_date: order?.show_report2partner_date,
      show_report2partner_doctor_date: order?.show_report2partner_doctor_date,
    } as ITestOrderInfo
  }

  return { getTestKits, getTestKit, formatTestKitInfo, formatTestKitAffiliateInfo, formatTestOrder }
}
