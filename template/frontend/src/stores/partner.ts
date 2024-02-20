import { reactive } from 'vue'
import axios from 'axios'

import { PARTNER_INFO_INIT_STATE } from '@/defaults/partner'
import { IPartner } from '@/types/data'

export const partnerConfigStore: IPartner = reactive({ ...PARTNER_INFO_INIT_STATE })

export async function getPartnerConfig(): Promise<IPartner | undefined> {
  /**
   * Get web config from store if it exists, otherwise get it directly from the server
   */
  try {
    if (partnerConfigStore.id) return partnerConfigStore
    const result = await axios.get('/api/partner/info')
    Object.assign(partnerConfigStore, result.data as IPartner)
    return result.data
  } catch (error) {
    console.error(error)
    return undefined
  }
}
