import { IChoice } from "@/types"
import { AffiliateStatus, IAffiliate } from "@/types/data"

export const AFFILIATE_STATUSES: AffiliateStatus[] = ['inactive', 'active']

export const AFFILIATE_FORM_INIT_STATE: IAffiliate = {
  id: null,
  name_en: '',
  name_th: '',
  location: '',
  type: '',
  primary_email: '',
  is_active: true,
}

export const AFFILIATE_TYPE_CHOICES: IChoice[] = [
  { label: 'affiliateType.Hospital', value: 'Hospital' },
  { label: 'affiliateType.Clinic', value: 'Clinic' },
  { label: 'affiliateType.Wellness Center', value: 'Wellness Center' },
  { label: 'affiliateType.Laboratory', value: 'Laboratory' },
]