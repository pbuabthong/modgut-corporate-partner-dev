export function useAffiliateTable() {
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
      sortable: true,
      scale: 1,
    },
  }

  return { headers }
}
