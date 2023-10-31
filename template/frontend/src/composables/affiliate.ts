import { IChoice } from '@/types'
import { IAffiliate, IAffiliateIdentifier } from '@/types/data'
import axios from 'axios'
import { ref } from 'vue'

export function useAffiliate() {
  const AFFILIATE_OPTIONS = ref<IChoice[]>([])

  async function getAffiliates() {
    const result = await axios.get(`/api/affiliate/list`)
    return result.data as IAffiliate[]
  }

  async function getAffiliateInfo(id: number) {
    const params = { params: { affiliate_id: id } }
    const result = await axios.get(`/api/affiliate/info`, params)
    return result.data as IAffiliate
  }

  function formatAffiliateIdentifiers(affiliates: IAffiliate[]) {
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
  function setAffiliateOptions(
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

  return { AFFILIATE_OPTIONS, getAffiliates, getAffiliateInfo, setAffiliateOptions }
}
