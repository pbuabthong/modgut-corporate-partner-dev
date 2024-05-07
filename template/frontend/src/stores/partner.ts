import { usePartner } from '@/composables/partner'
const { partnerInfo, partnerLogoUrl } = usePartner()

export { partnerInfo as partnerStore, partnerLogoUrl }
