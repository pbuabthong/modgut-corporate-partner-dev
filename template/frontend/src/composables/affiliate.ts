import { IChoice, IFilters } from '@/types'
import { IAffiliate } from '@/types/data'
import axios from 'axios'
import { ref } from 'vue'

export function useAffiliate() {
  const affiliates = ref<IAffiliate[]>([])
  const AFFILIATE_OPTIONS = ref<IChoice[]>([])

  async function getAffiliates(filters: IFilters) {
    const params = { params: { limit: filters.limit, texts: filters.searches } }
    const result = await axios.get(`/api/affiliate/list`, params)
    affiliates.value = result.data as IAffiliate[]
    return result.data as IAffiliate[]
  }

  async function getAffiliateInfo(id: string) {
    const params = { params: { affiliate_id: id } }
    const result = await axios.get(`/api/affiliate/info`, params)
    return result.data as IAffiliate
  }

  async function getCurrentAffiliateInfo() {
    const result = await axios.get(`/api/affiliate/current`)
    return result.data as IAffiliate
  }

  function formatLocaleName(affiliate: IAffiliate, withLocation: boolean = false) {
    const nameWithLocation = {
      th: `${affiliate.name_th} ${affiliate.location ? `(${affiliate.location})` : ''}`,
      en: `${affiliate.name_en} ${affiliate.location ? `(${affiliate.location})` : ''}`,
    }
    const name = { th: affiliate.name_th, en: affiliate.name_en }
    return withLocation ? nameWithLocation : name
  }

  // List of affiliates
  function setAffiliateOptions(
    affiliates: IAffiliate[],
    valueKey: keyof IAffiliate | null = null,
    withLocation: boolean = false
  ) {
    const options = affiliates.map((affiliate) => {
      return {
        value: valueKey ? affiliate[valueKey] : affiliate,
        label: formatLocaleName(affiliate, withLocation),
      }
    })
    AFFILIATE_OPTIONS.value.splice(0, AFFILIATE_OPTIONS.value.length, ...options)
  }

  return {
    affiliates,
    AFFILIATE_OPTIONS,
    getAffiliates,
    getAffiliateInfo,
    getCurrentAffiliateInfo,
    setAffiliateOptions,
  }
}
