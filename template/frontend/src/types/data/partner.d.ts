export interface IPartner {
  id: number | null
  name_th: string
  name_en: string
  type: string
  location: string
  domain_slug: string
  primary_email: string
  inter_call_code: string
  primary_mobile: string
  logo_image: string
  // Configuration
  A1_1_is_order_noti_from_modgut_to_partner_customer_allowed: boolean
  A1_1_1_day2delay_send_report: number | null
  A1_2_is_market_noti_from_modgut_to_partner_customer_allowed: boolean
  B1_email_notification_language: string
  B2_noti_recipient_org: string
  B2_1_noti_from_modgut_to_partner_email: string | null
  B2_2_noti_from_modgut_to_partner_doctor: boolean
  B3_1_noti_from_partner_to_affiliate_required: boolean
  B4_1_noti_from_affiliate_to_partner_required: boolean
  B4_2_noti_from_affiliate_to_partner_email: string | null
  C1_is_lifestyle_questionnaire_required: boolean
  C1_1_is_lifestyle_questionnaire_mandatory: boolean | null
  status: string
  vm_name: string
  ext_ip: string
  app_ver: string
  // Master Code
  accepted_test_kits: IMasterCode[]
}

export interface IPartnerDT {
  id: number
  name_th: string
  name_en: string
  type: string
  location: string
  is_active: boolean
}

export interface IWebConfig {
  C1_is_lifestyle_questionnaire_required: boolean
  C2_is_lifestyle_questionnaire_mandatory: boolean
}

export interface IMasterCode {
  id: string
  business: string
  distributor: string
  packages: string[]
}

export interface IMasterCodeDT {
  id: string
  business: string
  distributor: string
  packages: string[]
}
