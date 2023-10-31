export const tabConfig = {
  role: {
    dataKey: '',
    label: 'การตั้งค่าบทบาท',
    icon: 'fa-solid fa-users',
    isTable: true,
    titles: {
      mainPartner:{
        title: "พาร์ทเนอร์หลัก",
        icon: "fa-solid fa-users"
      }, 
      affiliate:{        
        title: "หน่วยงานย่อย",
        icon: "fa-solid fa-users"
      }
    }
  },
  website: {
    dataKey: '',
    label: 'การตั้งค่าเว็บไซต์',
    icon: 'fa-solid fa-globe',
    title:[
      "โลโก้ และข้อมูลเบื้องต้น", "A. การตั้งค่าเกี่ยวกับลูกค้าของพาร์ทเนอร์หลัก", "B. การแจ้งเตือน", "C. แบบสอบถาม Lifestyle"
    ],
    part: {
      logoAndInfo:{
        title: "โลโก้ และข้อมูลเบื้องต้น",
        logoUpload: true,
        containerType: "2Columns",
        inputBox: {
          slug:{
            id: "slug",
            label: "คำสำคัญ (สำหรับใส่ใน web url)",
            type: "text",
            span: 'tw-col-span-12',
          },
          partnerId:{
            id: "partnerId",
            label: "รหัสพาร์ทเนอร์หลัก",
            type: "text",
            span: 'tw-col-span-12',
          },
          type:{
            id: "type",
            label: "ประเภท",
            type: "dropdown",
            span: 'tw-col-span-12',
          },
          email:{
            id: "email",
            label: "อีเมล",
            type: "text",
            span: 'tw-col-span-12',
          },
          interCall:{
            id: "interCall",
            label: "รหัสโทรศัพท์",
            type: "text",
            span: 'sm:tw-col-span-4 tw-col-span-12',
          },
          phoneNumber:{
            id: "phoneNumber",
            label: "เบอร์โทรศัพท์",
            type: "text",
            span: 'sm:tw-col-span-8 tw-col-span-12',
          },
        }
      },
      mainPartnerToCustomerSetting:{
        title: "A. การตั้งค่าเกี่ยวกับลูกค้าของพาร์ทเนอร์หลัก",
        logoUpload: false,
        containerType: "",
        questions: {
          title:{
            id: "",
            label: "การอนุญาตให้ระบบมดกัต ส่งแจ้งตือน (Notifications) ไปยังลูกค้าโรงพยาบาล",
            size: "",
            subQuestions:{
              IS_ORDER_NOTI_FROM_MODGUT_TO_PARTNER_CUSTOMER_ALLOWED: {
                id: "",
                label: "1 Notifications เกี่ยวกับการรับตัวอย่างเข้าแล็บ และการออกรายงานผลตรวจ",
                choices: ["อนุญาต", "ไม่อนุญาต"],
                size: "",
              },
              IS_MARKET_NOTI_FROM_MODGUT_TO_PARTNER_CUSTOMER_ALLOWED: {
                id: "",
                label: "2 Notifications เกี่ยวกับข้อมูลการตลาด และแนะนำผลิตภัณฑ์ของมดกัต",
                choices: ["อนุญาต", "ไม่อนุญาต"],
                size: "",
              },
            }
          },
        }
      },
      notification:{
        title: "B. การแจ้งเตือน",
        logoUpload: false,
        containerType: "",
        questions: {
          EMAIL_NOTIFICATION_LANGUAGE: {
            id: "",
            label: "ภาษาที่ใช้ในการส่งแจ้งเตือนทางอีเมล (ส่งให้กับพาร์ทเนอร์หลัก)",
            choices: ["ไทย (Default)", "อังกฤษ"],
            size: "",
          },
          NOTI_RECIPIENT_ORG: {
            id: "",
            label: "การรับแจ้งเตือนของมดกัต",
            subLabel: "เช่น เรื่องเกี่ยวกับการรับตัวอย่างเข้าแล็บ หรือการออกรายงานผลตรวจ ",
            choices: ["พาร์ทเนอร์หลัก", "หน่วยงานย่อย"],
            size: "",
          },
          NOTI_RECIPIENT_AFF: {
            id: "",
            label: "การรับการแจ้งเตือนจาก พาร์ทเนอร์หลัก ไปยัง หน่วยงานย่อย",
            subLabel: "เช่น  เมื่อออกรายงานให้แพทย์และพยาบาล",
            choices: ["อีเมลกลางของหหน่วยงานย่อย"],
            size: "",
          },
          IS_NOTI_FROM_AFFILIATE_TO_PARTNER_REQUIRED: {
            id: "",
            label: "การรับการแจ้งเตือนจาก หน่วยงานย่อย ไปยัง พาร์ทเนอร์หลัก",
            subLabel: "เช่น  เมื่อมีการลงทะเบียนหลอดกับลูกค้า",
            choices: ["รับอีเมลแจ้งเตือน", "ไม่รับอีเมลแจ้งเตือน"],
            size: "",
          },
        }
      },
      lifestyleQuestionnaire:{
        title: "C. แบบสอบถาม Lifestyle",
        logoUpload: false,
        containerType: "",
        questions: {
          title:{
            id: "",
            label: "ต้องการ เปิดหรือปิด ฟังก์ชันการทำแบบสอบถามไลฟ์สไตล์ของลูกค้า ? ",
            size: "",
            subQuestions:{
              IS_LIFESTYLE_QUESTIONNAIRE_REQUIRED: {
                id: "",
                label: "1 Notifications เกี่ยวกับการรับตัวอย่างเข้าแล็บ และการออกรายงานผลตรวจ",
                choices: ["เปิดฟังก์ชันแบบสอบถาม (Default)", "ปิดฟังก์ชันแบบสอบถาม"],
                size: "",
              },
            },
          },
          IS_LIFESTYLE_QUESTIONNAIRE_MANDATORY: {
            id: "",
            label: "หากตอบข้อ 1 (เปิด) จะบังคับหรือไม่บังคับให้ตอบแบบสอบถามไลฟ์สไตล์ ?",
            choices: ["บังคับให้ทำแบบสอบถาม และมีการส่งอีเมลแจ้งเตือนแก่พาร์ทเนอร์หลัก", "ไม่บังคับให้ทำแบบสอบถาม และไม่มีการส่งอีเมลแจ้งเตือน (Default)"],
            size: "",
          },
        }
      },
    }
  },
}
