export function useCustomerTable() {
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
    account_type: {
      titleKey: 'title.accountType',
      sortable: true,
      scale: 1,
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

  return { headers }
}
