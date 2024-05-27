import { IChoice } from '@/types'
import { IPartner, IMasterCode } from '@/types/data'

export const SINGLE_PARTNER_TYPES = [
  'Single Hospital',
  'Single Wellness Center',
  'Single Clinic',
  'Single Laboratory',
]
export const GROUP_PARTNER_TYPES = ['Group of Hospitals', 'Group of Wellness Centers']
export const MODGUT_MANAGED_PARTNER_TYPES = ['Group of Small Partners']

export const PARTNER_INFO_INIT_STATE: IPartner = {
  id: null,
  name_th: '',
  name_en: '',
  domain_slug: '',
  type: '',
  location: '',
  primary_email: '',
  inter_call_code: '',
  primary_mobile: '',
  logo_image: '',
  // Web Configuration
  A1_1_is_order_noti_from_modgut_to_partner_customer_allowed: false,
  A1_1_1_day2delay_send_report: 0,
  A1_2_is_market_noti_from_modgut_to_partner_customer_allowed: false,
  B1_email_notification_language: 'thai',
  B2_noti_recipient_org: 'main_partner',
  B2_1_noti_from_modgut_to_partner_email: null,
  B2_2_noti_from_modgut_to_partner_doctor: false,
  B3_noti_from_partner_to_affiliate_email: null,
  B4_1_noti_from_affiliate_to_partner_required: false,
  B4_2_noti_from_affiliate_to_partner_email: null,
  C1_is_lifestyle_questionnaire_required: false,
  C1_1_is_lifestyle_questionnaire_mandatory: false,
  status: 'active',
  // Master Code
  accepted_test_kits: [],
}

export const MASTER_CODE_INIT_STATE: IMasterCode = {
  id: '',
  business: '',
  distributor: '',
  packages: [],
}

export const PARTNER_TYPE_CHOICES: IChoice[] = [
  { label: 'partnerType.Group of Hospitals', value: 'Group of Hospitals' },
  { label: 'partnerType.Group of Wellness Centers', value: 'Group of Wellness Centers' },
  { label: 'partnerType.Group of Small Partners', value: 'Group of Small Partners' },
  { label: 'partnerType.Single Hospital', value: 'Single Hospital' },
  { label: 'partnerType.Single Wellness Center', value: 'Single Wellness Center' },
  { label: 'partnerType.Single Clinic', value: 'Single Clinic' },
  { label: 'partnerType.Single Laboratory', value: 'Single Laboratory' },
]
