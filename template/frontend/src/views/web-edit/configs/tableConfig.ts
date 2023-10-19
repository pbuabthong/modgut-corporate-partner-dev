export const tableHeaders = {
  label: {
    titleKey: 'title.permission',
    sortable: false,
    scale: 2,
  },
  superAdmin: {
    titleKey: 'Super Admin',
    sortable: false,
    scale: 1,
  },
  admin: {
    titleKey: 'Admin',
    sortable: false,
    scale: 1,
  },
}

export const tableData = [
  {
    label: 'ชื่อของบทบาท',
    superAdmin: null,
    admin: null,
  },
  {
    label: 'การมองเห็นผลการตรวจ',
    superAdmin: 'ทั้งหมด',
    admin: true,
  },
]
