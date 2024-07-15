import { IChoice } from '@/types'
import {
  ICustomerProfile,
  IParentProfile,
  ICustomerRegistrationIdentifier,
  ITitleGenderMap,
  ICustomerIdentifier,
  IConsentInfo,
  IRegPartnerInfo,
} from '@/types/data'

import UNDERLYING_DISEASES_LIST from '@/assets/json/underlying-diseases.json'
import ABNORMALITIES_LIST from '@/assets/json/abnormalities.json'
import NATIONALITY_LIST from '@/assets/json/nation-wo-th.json'

export const THAI_NAME_REGEX = /^[ก-๏\s]+$/
export const ENGLISH_NAME_REGEX = /^[a-zA-Z\s]+$/

export const MASK_HN = '99-99-999999'

export const PARENT_PROFILE_FORM_INIT_STATE: IParentProfile = {
  id: null,
  title: '',
  first_name: '',
  middle_name: '',
  last_name: '',
  affiliates: [],
  nationality: 'Thai',
  identification_card_number: '',
  inter_call_code: null,
  mobile: null,
  relation: null,
  hn: '',
}

export const CUSTOMER_PROFILE_FORM_INIT_STATE: ICustomerProfile = {
  id: null,
  hn: '',
  affiliates: [],
  nationality: 'Thai',
  identification_card_number: '',
  pref_lang: 'thai',
  notify_lang: 'thai',
  title: '',
  first_name: '',
  middle_name: '',
  last_name: '',
  dob: '',
  age: 0,
  gender: '',
  religion: null,
  weight: 0,
  height: 0,
  bmi: 0,
  inter_call_code: null,
  mobile: null,
  have_underlying_disease: true,
  have_abnormality: true,
  underlying_diseases: { ...UNDERLYING_DISEASES_LIST },
  abnormalities: { ...ABNORMALITIES_LIST },
  other_underlying_diseases: null,
  other_abnormalities: null,
  have_other_underlying_diseases: false,
  have_other_abnomalities: false,
  // Config
  allow_edit_by_third_party: true,
  // Minor Profile
  relation: null,
  parent_id: null,
  parent_profile: { ...PARENT_PROFILE_FORM_INIT_STATE },
}

export const CUSTOMER_IDENTIFIER_INIT_STATE: ICustomerIdentifier = {
  hn: '',
  fullname: '',
  dob: '',
}

export const CUSTOMER_REGISTRATION_STORE_INIT_STATE: ICustomerRegistrationIdentifier = {
  id: undefined,
  hn: '',
  fullname: '',
  dob: '',
  parent_identification_card_number: undefined,
  parent_fullname: '',
}

export const PROFILE_NATIONALITY_OTHER_CHOICES: IChoice[] = NATIONALITY_LIST.map((nation) => ({
  label: nation,
  value: nation,
}))

export const ADULT_TITLE_CHOICES: IChoice[] = [
  { label: 'nameTitle.mr', value: 'Mr.' },
  { label: 'nameTitle.mrs', value: 'Mrs.' },
  { label: 'nameTitle.ms', value: 'Ms.' },
]

export const ALL_TITLE_CHOICES: IChoice[] = [
  { label: 'nameTitle.master', value: 'Master' },
  { label: 'nameTitle.miss', value: 'Miss' },
  { label: 'nameTitle.mr', value: 'Mr.' },
  { label: 'nameTitle.ms', value: 'Ms.' },
  { label: 'nameTitle.mrs', value: 'Mrs.' },
]

export const RELATION_CHOICES: IChoice[] = [
  { label: 'relation.child', value: 'CHILD' },
  { label: 'relation.grandchild', value: 'GRANDCHILD' },
]

export const PROFILE_RELIGION_CHOICES: IChoice[] = [
  { label: 'religion.buddhism', value: 'buddhism' },
  { label: 'religion.christianity', value: 'christianity' },
  { label: 'religion.islam', value: 'islam' },
  { label: 'religion.hinduism', value: 'hinduism' },
  { label: 'religion.sikhism', value: 'sikhism' },
  { label: 'religion.judaism', value: 'judaism' },
  { label: 'religion.not-specified', value: 'not-specified' },
]

export const TITLE_GENDER_MAP: ITitleGenderMap = {
  'Mr.': 'male',
  'Mrs.': 'female',
  'Ms.': 'female',
  'Miss': 'female',
  'Master': 'male',
}

export const CONSENT_INFO_INIT_STATE: IConsentInfo = {
  amount: 0,
  consent_date: '',
  consent_destination: '',
  consent_method: '',
  consent_requester: null,
  consent_type: '',
  file_path: '',
  consent_provider: '',
}

export const REG_PARTNER_INFO_INIT_STATE: IRegPartnerInfo = {
  amount: 0,
  permission_date: '',
  permission_destination: '',
  permission_method: '',
  permission_requester: null,
  permission_type: '',
  file_path: '',
}

export const CONSENT_METHOD_CHOICES = [
  { label: 'Modgut Client', value: 'client_app' },
  { label: 'Partner System via SMS', value: 'partner_sms' },
  { label: 'Partner System via Email', value: 'partner_email' },
  { label: 'Partner System via Paper', value: 'partner_paper' },
]
