import { ref } from 'vue'
import axios from 'axios'

import { IDropdownOption } from '@/types'
import { IAffiliate, IAffiliateIdentifier } from '@/types/data'

export const AFFILIATE_OPTIONS = ref<IDropdownOption[]>([])

export async function getAffiliates() {
  const result = await axios.get(`/api/affiliate/list`)
  return result.data as IAffiliate[]
}

export async function getAffiliateInfo(id: number) {
  const params = { params: { affiliate_id: id } }
  const result = await axios.get(`/api/affiliate/info`, params)
  return result.data as IAffiliate
}

export function formatAffiliateIdentifiers(affiliates: IAffiliate[]) {
  return affiliates.map((affiliate) => ({
    id: affiliate.id,
    name: affiliate.name,
    location: affiliate.location,
    type: affiliate.type,
    primary_email: affiliate.primary_email,
    is_active: affiliate.is_active,
  })) as IAffiliateIdentifier[]
}

// List of affiliates
export function setAffiliateOptions(
  affiliates: IAffiliate[],
  valueKey: keyof IAffiliateIdentifier | null = null
) {
  const inputList = formatAffiliateIdentifiers(affiliates)
  const options = inputList.map((item) => ({
    label: item.name,
    value: valueKey ? item[valueKey] : item,
  }))
  AFFILIATE_OPTIONS.value.splice(0, AFFILIATE_OPTIONS.value.length, ...options)
}
