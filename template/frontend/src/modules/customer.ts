import { ICustomerProfile } from '@/types/data'
import axios from 'axios'

export async function getCustomerInfo(id: number) {
  const params = { id }
  const result = await axios.get('/api/customer_account/info', { params })
  return result.data as ICustomerProfile
}
