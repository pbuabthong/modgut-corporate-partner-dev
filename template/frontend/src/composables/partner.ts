import { ref } from 'vue'
import axios from 'axios'

import { PARTNER_INFO_INIT_STATE } from '@/defaults/partner'
import { IPartner } from '@/types/data'

export function usePartner() {
  const partnerInfo = ref<IPartner>({ ...PARTNER_INFO_INIT_STATE })

  async function getPartnerInfo() {
    try {
      const result = await axios.get('/api/partner/info')
      partnerInfo.value = result.data
      return result.data as IPartner
    } catch (error) {
      console.error(error)
    }
  }

  async function init() {
    await getPartnerInfo()
  }
  init()

  return { partnerInfo, getPartnerInfo }
}
