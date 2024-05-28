export function useKitTable() {
  const headers = {
    hash_code: {
      titleKey: 'id.kit',
      sortable: true,
      scale: 1,
    },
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

  return { headers }
}
