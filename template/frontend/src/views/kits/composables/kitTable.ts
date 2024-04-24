import { useI18n } from 'vue-i18n'

export function useKitTable() {
  const { t } = useI18n()

  const searchableFields = [t('title.labNumber'), t('id.kit'), t('title.hn'), t('title.status')]

  const headers = {
    lab_number: {
      titleKey: 'title.labNumber',
      sortable: true,
      scale: 1,
    },
    customer: {
      titleKey: 'title.hn',
      sortable: true,
      scale: 2,
    },
    affiliate: {
      titleKey: 'title.affiliate',
      sortable: true,
      scale: 2,
    },
    status: {
      titleKey: 'title.status',
      sortable: true,
      scale: 1,
    },
    register_date: {
      titleKey: 'date.kitRegister',
      sortable: true,
      scale: 0.75,
    },
  }

  return { searchableFields, headers }
}
