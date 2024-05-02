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

export function getPartnerHostname(partnerInfo: IPartner): string {
  /**
   * Get the partner hostname
   * @params partner: IPartner
   * @returns string
   */
  return location.protocol == 'https:'
    ? `https://${partnerInfo.domain_slug}.modgut.com`
    : `http://${partnerInfo.ext_ip}:8080`
}
