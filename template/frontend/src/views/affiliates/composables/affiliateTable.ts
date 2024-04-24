import { useI18n } from 'vue-i18n'

export function useAffiliateTable() {
  const { t } = useI18n()

  const searchableFields = [
    t('id.affiliate'),
    t('title.affiliateName'),
    t('title.type'),
    t('title.email'),
  ]

  const headers = {
    id: {
      titleKey: 'id.affiliate',
      sortable: true,
      scale: 1,
    },
    name_en: {
      titleKey: 'title.affiliateName',
      sortable: true,
      scale: 2,
    },
    type: {
      titleKey: 'title.type',
      sortable: true,
      scale: 1,
    },
    is_active: {
      titleKey: 'title.status',
      sortable: true,
      scale: 1.5,
    },
    primary_email: {
      titleKey: 'title.email',
      sortable: false,
      scale: 1,
    },
  }

  return { searchableFields, headers }
}
