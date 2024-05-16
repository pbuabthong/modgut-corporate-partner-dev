export function useAccountTable() {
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
    email: {
      titleKey: 'title.contactChannel',
      sortable: true,
      scale: 2,
    },
    is_active: {
      titleKey: 'title.status',
      sortable: true,
      scale: 1,
    },
  }

  return { headers }
}
