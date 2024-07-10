export function useExistingCustomerTable() {
  const headers = {
    hn: {
      titleKey: 'title.hn',
      sortable: true,
      scale: 2,
    },
    fullname: {
      titleKey: 'title.fullname',
      sortable: true,
      scale: 3,
    },
    account_type: {
      titleKey: 'title.accountType',
      sortable: true,
      scale: 2,
    },
    register_status: {
      titleKey: 'title.customerRegisterStatus',
      sortable: true,
      scale: 0.5,
    },
    number_of_registered_kit: {
      titleKey: 'title.kitRegisteredNumber',
      sortable: true,
      scale: 0.5,
    },
    status: {
      titleKey: 'title.consentStatus',
      sortable: true,
      scale: 2,
    },
  }

  return { headers }
}
