export const tableTitles = {
  mainPartner: {
    title: 'title.partner',
    icon: 'fa-solid fa-users',
  },
  affiliate: {
    title: 'title.affiliate',
    icon: 'fa-solid fa-users',
  },
}

export const tableHeaders = {
  mainPartner: {
    label: {
      titleKey: 'permission.permission',
      sortable: false,
      scale: 2,
    },
    'Super Admin': {
      titleKey: 'Super Admin',
      sortable: false,
      scale: 1,
    },
    'Admin': {
      titleKey: 'Admin',
      sortable: false,
      scale: 2,
    },
  },
  affiliate: {
    label: {
      titleKey: 'permission.permission',
      sortable: false,
      scale: 2,
    },
    'Site Admin': {
      titleKey: 'Site Admin',
      sortable: false,
      scale: 1,
    },
    'Doctor': {
      titleKey: 'Doctor',
      sortable: false,
      scale: 1,
    },
    'Nurse': {
      titleKey: 'Nurse',
      sortable: false,
      scale: 1,
    },
  },
}

export const tableData = [
  {
    //ชื่อของบทบาท
    label: 'permission.p1',
    'Super Admin': {
      title: 'Super Admin',
      addAble: false,
    },
    'Admin': {
      title: 'Admin',
      addAble: true,
    },
    'Site Admin': {
      title: 'Site Admin',
      addAble: true,
    },
    'Doctor': {
      title: 'Doctor',
      addAble: true,
    },
    'Nurse': {
      title: 'Nurse',
      addAble: true,
    },
  },
  {
    //การมองเห็นผลการตรวจ
    label: 'permission.p2',
    'Super Admin': 'permission.all',
    'Admin': 'permission.all',
    'Site Admin': 'permission.onlyInUnitEntity',
    'Doctor': 'permission.onlyUnderResponsibility',
    'Nurse': 'permission.onlyInUnitEntity',
  },
  {
    //การมองเห็นรายการชุดตรวจ
    label: 'permission.p3',
    'Super Admin': 'permission.all',
    'Admin': 'permission.all',
    'Site Admin': 'permission.onlyInUnitEntity',
    'Doctor': 'permission.onlyUnderResponsibility',
    'Nurse': 'permission.onlyInUnitEntity',
  },
  {
    //การมองเห็นแถบสถานะชุดตรวจ
    label: 'permission.p4',
    'Super Admin': true,
    'Admin': true,
    'Site Admin': false,
    'Doctor': false,
    'Nurse': false,
  },
  {
    //การอนุมัติรายงาน
    label: 'permission.p5',
    'Super Admin': true,
    'Admin': true,
    'Site Admin': false,
    'Doctor': false,
    'Nurse': false,
  },
  {
    //การมองเห็นข้อมูลและรายการลูกค้า
    label: 'permission.p6',
    'Super Admin': 'permission.all',
    'Admin': 'permission.all',
    'Site Admin': 'permission.onlyInUnitEntity',
    'Doctor': 'permission.onlyUnderResponsibility',
    'Nurse': 'permission.onlyInUnitEntity',
  },
  {
    //การแก้ไขข้อมูลลูกค้า
    label: 'permission.p7',
    'Super Admin': true,
    'Admin': true,
    'Site Admin': true,
    'Doctor': false,
    'Nurse': true,
  },
  {
    //การมองเห็นหน่วยงานในเครือ
    label: 'permission.p8',
    'Super Admin': true,
    'Admin': true,
    'Site Admin': false,
    'Doctor': false,
    'Nurse': false,
  },
  {
    //การสร้างและแก้ไขข้อมูลหน่วยงานในเครือ
    label: 'permission.p9',
    'Super Admin': true,
    'Admin': false,
    'Site Admin': false,
    'Doctor': false,
    'Nurse': false,
  },
  {
    //การมองเห็นรายการและข้อมูลบัญชีผู้ใช้
    label: 'permission.p10',
    'Super Admin': 'permission.all',
    'Admin': 'permission.all',
    'Site Admin': 'permission.onlyInUnitEntity',
    'Doctor': false,
    'Nurse': false,
  },
  {
    //การสร้างและแก้ไขข้อมูลบัญชีผู้ใช้
    label: 'permission.p11',
    'Super Admin': true,
    'Admin': false,
    'Site Admin': true,
    'Doctor': false,
    'Nurse': false,
  },
  {
    //การลงเบียนชุดตรวจ
    label: 'permission.p12',
    'Super Admin': false,
    'Admin': false,
    'Site Admin': true,
    'Doctor': false,
    'Nurse': true,
  },
  {
    //การตั้งค่าเว็บไซต์และบทบาท
    label: 'permission.p13',
    'Super Admin': true,
    'Admin': false,
    'Site Admin': false,
    'Doctor': false,
    'Nurse': false,
  },
]
