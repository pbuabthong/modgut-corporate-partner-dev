export const tableTitles = {
  mainPartner: {
    title: 'พาร์ทเนอร์หลัก',
    icon: 'fa-solid fa-users',
  },
  affiliate: {
    title: 'หน่วยงานย่อย',
    icon: 'fa-solid fa-users',
  },
}

export const tableHeaders = {
  mainPartner: {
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
      scale: 2,
    },
  },
  affiliate: {
    label: {
      titleKey: 'title.permission',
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
    label: 'ชื่อของบทบาท',
    superAdmin: [{addAble:false}, 'Super Admin'],
    admin: ['Admin'],
    siteAdmin: ['Site Admin'],
    doctor: ['Doctor'],
    medicalSupport: ['Medical Support'],
  },
  {
    label: 'การมองเห็นผลการตรวจ',
    superAdmin: 'ทั้งหมด',
    admin: 'ทั้งหมด',
    siteAdmin: 'เฉพาะในหน่วยงาน',
    doctor: 'เฉพาะในความดูแล',
    medicalSupport: 'เฉพาะในหน่วยงาน',
  },
  {
    label: 'การมองเห็นรายการชุดตรวจ',
    superAdmin: 'ทั้งหมด',
    admin: 'ทั้งหมด',
    siteAdmin: 'เฉพาะในหน่วยงาน',
    doctor: 'เฉพาะในความดูแล',
    medicalSupport: 'เฉพาะในหน่วยงาน',
  },
  {
    label: 'การมองเห็นแถบสถานะชุดตรวจ',
    superAdmin: true,
    admin: true,
    siteAdmin: false,
    doctor: false,
    medicalSupport: false,
  },
  {
    label: 'การอนุมัติรายงาน',
    superAdmin: true,
    admin: true,
    siteAdmin: false,
    doctor: false,
    medicalSupport: false,
  },
  {
    label: 'การมองเห็นข้อมูลและรายการลูกค้า',
    superAdmin: 'ทั้งหมด',
    admin: 'ทั้งหมด',
    siteAdmin: 'เฉพาะในหน่วยงาน',
    doctor: 'เฉพาะในความดูแล',
    medicalSupport: 'เฉพาะในหน่วยงาน',
  },
  {
    label: 'การแก้ไขข้อมูลลูกค้า',
    superAdmin: true,
    admin: true,
    siteAdmin: true,
    doctor: false,
    medicalSupport: true,
  },
  {
    label: 'การมองเห็นหน่วยงานในเครือ',
    superAdmin: true,
    admin: true,
    siteAdmin: false,
    doctor: false,
    medicalSupport: false,
  },
  {
    label: 'การสร้างและแก้ไขข้อมูลหน่วยงานในเครือ',
    superAdmin: true,
    admin: false,
    siteAdmin: false,
    doctor: false,
    medicalSupport: false,
  },
  {
    label: 'การมองเห็นรายการและข้อมูลบัญชีผู้ใช้',
    superAdmin: 'ทั้งหมด',
    admin: 'ทั้งหมด',
    siteAdmin: 'เฉพาะในหน่วยงาน',
    doctor: false,
    medicalSupport: false,
  },
  {
    label: 'การสร้างและแก้ไขข้อมูลบัญชีผู้ใช้',
    superAdmin: true,
    admin: false,
    siteAdmin: true,
    doctor: false,
    medicalSupport: false,
  },
  {
    label: 'การลงเบียนชุดตรวจ',
    superAdmin: false,
    admin: false,
    siteAdmin: true,
    doctor: false,
    medicalSupport: true,
  },
  {
    label: 'การตั้งค่าเว็บไซต์และบทบาท',
    superAdmin: true,
    admin: false,
    siteAdmin: false,
    doctor: false,
    medicalSupport: false,
  },
]
