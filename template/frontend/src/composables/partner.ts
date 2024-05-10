import { ref } from 'vue'
import axios from 'axios'

import { PARTNER_INFO_INIT_STATE } from '@/defaults/partner'
import { IPartner } from '@/types/data'

export function usePartner() {
  const partnerInfo = ref<IPartner>({ ...PARTNER_INFO_INIT_STATE })
  const partnerLogoUrl = ref<string>('')

  async function getPartnerInfo() {
    try {
      const result = await axios.get('/api/partner/info')
      partnerInfo.value = result.data
      return result.data as IPartner
    } catch (error) {
      console.error(error)
    }
  }

  async function getPartnerLogoImage() {
    /**
     * Get partner logo image
     * @params partner: IPartner
     * @returns string (url)
     */
    try {
      const result = await axios.get('/api/partner/logo', { responseType: 'blob' })
      partnerLogoUrl.value = URL.createObjectURL(result.data)
      return partnerLogoUrl.value
    } catch (error) {
      console.error("Error: Can't get partner logo image")
    }
  }

  async function init() {
    await getPartnerInfo()
    await getPartnerLogoImage()
  }
  init()

  return { partnerInfo, partnerLogoUrl, getPartnerInfo }
}
