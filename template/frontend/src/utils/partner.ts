import { IPartner } from '@/types/data'

import { SINGLE_PARTNER_TYPES } from '@/defaults/partner'

export function checkSinglePartner(partner: IPartner): boolean {
  /**
   * Check if the partner is a single partner
   * @params partner: IPartner
   * @returns boolean
   */
  return SINGLE_PARTNER_TYPES.includes(partner.type)
}
