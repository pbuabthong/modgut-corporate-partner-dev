import { useI18n } from 'vue-i18n'

export function useAccountTable() {
  const { t } = useI18n()

  const searchableFields = [
    t('id.account'),
    t('title.first_name'),
    t('title.middle_name'),
    t('title.last_name'),
    t('title.affiliate'),
    t('title.contactChannel'),
  ]

  const headers = {
    id: {
      titleKey: 'id.account',
      sortable: true,
      scale: 1,
    },
    fullname: {
      titleKey: 'title.fullname',
      sortable: true,
      scale: 3,
    },
    roles: {
      titleKey: 'title.role',
      sortable: true,
      scale: 2,
    },
    affiliate: {
      titleKey: 'title.affiliate',
      sortable: true,
      scale: 3,
    },
    contact: {
      titleKey: 'title.contactChannel',
      sortable: false,
      scale: 2,
    },
    is_active: {
      titleKey: 'title.status',
      sortable: true,
      scale: 1,
    },
  }

  return { searchableFields, headers }
}
