import { useI18n } from 'vue-i18n'

export function useCustomerTable() {
  const { t } = useI18n()

  const searchableFields = [
    t('title.hn'),
    t('title.first_name'),
    t('title.middle_name'),
    t('title.last_name'),
  ]

  const headers = {
    hn: {
      titleKey: 'title.hn',
      sortable: true,
      scale: 1,
    },
    fullname: {
      titleKey: 'title.fullname',
      sortable: true,
      scale: 2,
    },
    affiliate: {
      titleKey: 'title.affiliate',
      sortable: true,
      scale: 2,
    },
    number_of_registered_kit: {
      titleKey: 'title.kitRegisteredNumber',
      sortable: true,
      scale: 1.5,
    },
    status: {
      titleKey: 'title.consentStatus',
      sortable: true,
      scale: 1,
    },
  }

  return { searchableFields, headers }
}
