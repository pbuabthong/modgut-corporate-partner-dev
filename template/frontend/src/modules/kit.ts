import axios from 'axios'
import { getFullname } from '@/utils/profile'

import { ITestKit, ITestKitDT } from '@/types/data'

export async function getTestKits(cid: number | undefined = undefined) {
  const params = { params: { customer_id: cid } }
  const result = await axios.get('/api/kit/registered/list', params)
  return result.data as ITestKit[]
}

export function insertTestKitDT(kits: ITestKit[]) {
  const testKitDT = kits.map((kit) => {
    return {
      lab_number: kit.lab_number,
      hash_code: kit.hash_code,
      hn: kit.customer.hn,
      customer: getFullname(kit.customer),
      affiliate: kit.affiliate.name,
      location: kit.affiliate.location,
      status: kit.status,
      estimate_date: kit.estimate_date,
      register_date: kit.register_date,
    }
  })
  return testKitDT as ITestKitDT[]
}
