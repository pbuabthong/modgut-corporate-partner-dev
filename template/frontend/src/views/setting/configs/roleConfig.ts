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
    superAdmin: {
      titleKey: 'Super Admin',
      sortable: false,
      scale: 1,
    },
    admin: {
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
    siteAdmin: {
      titleKey: 'Site Admin',
      sortable: false,
      scale: 1,
    },
    doctor: {
      titleKey: 'Doctor',
      sortable: false,
      scale: 1,
    },
    medicalSupport: {
      titleKey: 'Medical Support',
      sortable: false,
      scale: 1,
    },
  },
}

export const tableData = [
  {
    //ชื่อของบทบาท
    label: 'permission.p1',
    superAdmin: {
      title: 'Super Admin',
      addAble: false,
    },
    admin: {
      title: 'Admin',
      addAble: true,
    },
    siteAdmin: {
      title: 'Site Admin',
      addAble: true,
    },
    doctor: {
      title: 'Doctor',
      addAble: true,
    },
    medicalSupport: {
      title: 'Medical Support',
      addAble: true,
    },
  },
  {
    //การมองเห็นผลการตรวจ
    label: 'permission.p2',
    superAdmin: 'permission.all',
    admin: 'permission.all',
    siteAdmin: 'permission.onlyInUnitEntity',
    doctor: 'permission.onlyUnderResponsibility',
    medicalSupport: 'permission.onlyInUnitEntity',
  },
  {
    //การมองเห็นรายการชุดตรวจ
    label: 'permission.p3',
    superAdmin: 'permission.all',
    admin: 'permission.all',
    siteAdmin: 'permission.onlyInUnitEntity',
    doctor: 'permission.onlyUnderResponsibility',
    medicalSupport: 'permission.onlyInUnitEntity',
  },
  {
    //การมองเห็นแถบสถานะชุดตรวจ
    label: 'permission.p4',
    superAdmin: true,
    admin: true,
    siteAdmin: false,
    doctor: false,
    medicalSupport: false,
  },
  {
    //การอนุมัติรายงาน
    label: 'permission.p5',
    superAdmin: true,
    admin: true,
    siteAdmin: false,
    doctor: false,
    medicalSupport: false,
  },
  {
    //การมองเห็นข้อมูลและรายการลูกค้า
    label: 'permission.p6',
    superAdmin: 'permission.all',
    admin: 'permission.all',
    siteAdmin: 'permission.onlyInUnitEntity',
    doctor: 'permission.onlyUnderResponsibility',
    medicalSupport: 'permission.onlyInUnitEntity',
  },
  {
    //การแก้ไขข้อมูลลูกค้า
    label: 'permission.p7',
    superAdmin: true,
    admin: true,
    siteAdmin: true,
    doctor: false,
    medicalSupport: true,
  },
  {
    //การมองเห็นหน่วยงานในเครือ
    label: 'permission.p8',
    superAdmin: true,
    admin: true,
    siteAdmin: false,
    doctor: false,
    medicalSupport: false,
  },
  {
    //การสร้างและแก้ไขข้อมูลหน่วยงานในเครือ
    label: 'permission.p9',
    superAdmin: true,
    admin: false,
    siteAdmin: false,
    doctor: false,
    medicalSupport: false,
  },
  {
    //การมองเห็นรายการและข้อมูลบัญชีผู้ใช้
    label: 'permission.p10',
    superAdmin: 'permission.all',
    admin: 'permission.all',
    siteAdmin: 'permission.onlyInUnitEntity',
    doctor: false,
    medicalSupport: false,
  },
  {
    //การสร้างและแก้ไขข้อมูลบัญชีผู้ใช้
    label: 'permission.p11',
    superAdmin: true,
    admin: false,
    siteAdmin: true,
    doctor: false,
    medicalSupport: false,
  },
  {
    //การลงเบียนชุดตรวจ
    label: 'permission.p12',
    superAdmin: false,
    admin: false,
    siteAdmin: true,
    doctor: false,
    medicalSupport: true,
  },
  {
    //การตั้งค่าเว็บไซต์และบทบาท
    label: 'permission.p13',
    superAdmin: true,
    admin: false,
    siteAdmin: false,
    doctor: false,
    medicalSupport: false,
  },
]
