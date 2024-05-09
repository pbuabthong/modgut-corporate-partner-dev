import { ITestKitForm } from '@/types/form'

export const config = {
  hash_code: {
    dataKey: 'hash_code',
    label: 'id.kit',
    span: 'sm:tw-col-span-6 tw-col-span-12',
  },
  package: {
    dataKey: 'package',
    label: 'title.kitPackage',
    span: 'sm:tw-col-span-6 tw-col-span-12',
  },
  doctor_partner: {
    dataKey: 'doctor_partner',
    label: 'title.kitDoctorPartner',
    span: 'sm:tw-col-span-6 tw-col-span-12',
  },
  register_date: {
    dataKey: 'register_date',
    type: 'date',
    label: 'date.kitRegister',
    span: 'tw-col-span-6',
  },
  consent_requester: {
    dataKey: 'consent_requester',
    label: 'title.consentRequester',
    span: 'lg:tw-col-span-3 tw-col-span-6',
  },
  consent_type: {
    dataKey: 'consent_type',
    label: 'title.consentType',
    span: 'lg:tw-col-span-3 tw-col-span-6',
  },
  consent_destination: {
    dataKey: 'consent_destination',
    label: 'title.consentDestination',
    span: 'lg:tw-col-span-3 tw-col-span-6',
  },
  consent_date: {
    dataKey: 'consent_date',
    type: 'date',
    label: 'date.consent',
    span: 'lg:tw-col-span-3 tw-col-span-6',
  },
} as ITestKitForm

import { usePartner } from '@/composables/partner'
const { partnerInfo } = usePartner()

const baseTabConfig = {
  detail: {
    label: 'title.kitShort',
    icon: 'fa-solid fa-vial',
  },
  questionnaire: {
    label: 'title.questionnaire',
    icon: 'fa-solid fa-clipboard-question',
  },
  report: {
    label: 'title.testReport',
    icon: 'fa-solid fa-file-contract',
  },
  consent: {
    label: 'title.consent',
    icon: 'fa-solid fa-file-pdf',
  },
};

export const tabConfig = !partnerInfo.value.C1_is_lifestyle_questionnaire_required
  ? Object.fromEntries(
    Object.entries(baseTabConfig).filter(([key]) => key !== 'questionnaire')
  )
  : baseTabConfig;