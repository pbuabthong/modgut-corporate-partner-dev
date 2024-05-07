import { usePartner } from '@/composables/partner'
const { partnerInfo, partnerLogoUrl, getPartnerInfo } = usePartner()

export { partnerInfo as partnerStore, partnerLogoUrl, getPartnerInfo as refreshPartnerStore }
