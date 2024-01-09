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

  async function getAffiliateInfo(id: string) {
    const params = { params: { affiliate_id: id } }
    const result = await axios.get(`/api/affiliate/info`, params)
    return result.data as IAffiliate
  }

  async function getCurrentAffiliateInfo() {
    const result = await axios.get(`/api/affiliate/current`)
    return result.data as IAffiliate
  }

  function formatAffiliateIdentifiers(affiliates: IAffiliate[], withLocation: boolean = false) {
    return affiliates.map((affiliate) => {
      const nameWithLocation = `${affiliate.name} ${
        affiliate.location ? `(${affiliate.location})` : ''
      }`.trimEnd()
      return {
        id: affiliate.id,
        name: affiliate.name,
        display: withLocation ? nameWithLocation : affiliate.name,
      }
    }) as IAffiliateIdentifier[]
  }

  // List of affiliates
  function setAffiliateOptions(
    affiliates: IAffiliate[],
    valueKey: keyof IAffiliateIdentifier | null = null,
    withLocation: boolean = false
  ) {
    const inputList = formatAffiliateIdentifiers(affiliates, withLocation)
    const options = inputList.map((item) => ({
      label: item.display,
      value: valueKey ? item[valueKey] : item,
    }))
    AFFILIATE_OPTIONS.value.splice(0, AFFILIATE_OPTIONS.value.length, ...options)
  }

  return {
    AFFILIATE_OPTIONS,
    getAffiliates,
    getAffiliateInfo,
    getCurrentAffiliateInfo,
    setAffiliateOptions,
  }
}
