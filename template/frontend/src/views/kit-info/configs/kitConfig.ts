import { ITestKitForm } from '@/types/form'

export const config = {
  hash_code: {
    dataKey: 'hash_code',
    label: 'id.kit',
    span: 'sm:tw-col-span-4 tw-col-span-12',
  },
  package: {
    dataKey: 'package',
    label: 'title.kitPackage',
    span: 'sm:tw-col-span-4 tw-col-span-12',
  },
  doctor_partner: {
    dataKey: 'doctor_partner',
    label: 'title.kitDoctorPartner',
    span: 'sm:tw-col-span-4 tw-col-span-12',
  },
  affiliate: {
    dataKey: 'affiliate',
    label: 'title.affiliate',
    span: 'sm:tw-col-span-4 tw-col-span-12',
  },
  location: {
    dataKey: 'location',
    label: 'title.affiliateLocation',
    span: 'sm:tw-col-span-5 tw-col-span-12',
  },
  register_date: {
    dataKey: 'register_date',
    type: 'date',
    label: 'date.kitRegister',
    span: 'tw-col-span-3',
  },
  consent_requester: {
    dataKey: 'consent_requester',
    label: 'title.consentRequester',
    span: 'tw-col-span-4',
  },
  consent_type: {
    dataKey: 'consent_type',
    label: 'title.consentType',
    span: 'tw-col-span-2',
  },
  consent_destination: {
    dataKey: 'consent_destination',
    label: 'title.consentDestination',
    span: 'tw-col-span-3',
  },
  consent_date: {
    dataKey: 'consent_date',
    type: 'date',
    label: 'date.consent',
    span: 'tw-col-span-3',
  },
} as ITestKitForm

export const tabConfig = {
  detail: {
    label: 'title.kit',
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
}
