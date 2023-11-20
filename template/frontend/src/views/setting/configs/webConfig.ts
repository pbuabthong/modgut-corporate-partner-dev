// TODO: Better organize this interface
import {IPartnerForm} from '@/types/form'

interface IWebConfig {
  logoAndInfo: { [key: string]: any }
  mainPartnerToCustomerSetting: { [key: string]: any }
  notification: { [key: string]: any }
  lifestyleQuestionnaire: { [key: string]: any }
}

const infoConfig = {
  domain_slug: {
    dataKey: 'domain_slug',
    label: 'title.slug',
    type: 'text',
    span: 'tw-col-span-12',
    required: true,
  },
  id: {
    dataKey: 'id',
    label: 'id.partner',
    type: 'text',
    span: 'tw-col-span-12',
    required: true,
  },
  type: {
    dataKey: 'type',
    label: 'title.type',
    type: 'dropdown',
    span: 'tw-col-span-12',
    required: true,
  },
  primary_email: {
    dataKey: 'primary_email',
    label: 'title.email',
    type: 'text',
    span: 'tw-col-span-12',
    required: true,
  },
  inter_call_code: {
    dataKey: 'inter_call_code',
    label: 'title.callCode',
    type: 'text',
    span: 'sm:tw-col-span-5 tw-col-span-12',
  },
  primary_mobile: {
    dataKey: 'primary_mobile',
    label: 'title.mobile',
    type: 'text',
    span: 'sm:tw-col-span-7 tw-col-span-12',
    helpText: 'instruction.mobileWithoutZero'
  },
} as IPartnerForm

export const webConfig = {
  logoAndInfo: {
    title: 'webSetting.logoAndInfo',
    logoUpload: true,
    containerType: '2Columns',
    inputBox: infoConfig,
  },
  mainPartnerToCustomerSetting:{
        title: "webSetting.partnerCustomer",
        logoUpload: false,
        containerType: "",
        questions: {
          title:{
            id: "",
            //การอนุญาตให้ระบบมดกัต ส่งแจ้งตือน (Notifications) ไปยังลูกค้าโรงพยาบาล
            label: "webSetting.aQ1",
            size: "",
            subQuestions:{
              IS_ORDER_NOTI_FROM_MODGUT_TO_PARTNER_CUSTOMER_ALLOWED: {
                id: "",
                //1 Notifications เกี่ยวกับการรับตัวอย่างเข้าแล็บ และการออกรายงานผลตรวจ
                label: "webSetting.aQ1_1",
                choices: ["common.allow", "common.notAllow"],
                size: "",
              },
              IS_MARKET_NOTI_FROM_MODGUT_TO_PARTNER_CUSTOMER_ALLOWED: {
                id: "",
                //2 Notifications เกี่ยวกับข้อมูลการตลาด และแนะนำผลิตภัณฑ์ของมดกัต
                label: "webSetting.aQ1_2",
                choices: ["common.allow", "common.notAllow"],
                size: "",
              },
            }
          },
        }
      },
      notification:{
        title: "webSetting.notification",
        logoUpload: false,
        containerType: "",
        questions: {
          EMAIL_NOTIFICATION_LANGUAGE: {
            id: "",
            //ภาษาที่ใช้ในการส่งแจ้งเตือนทางอีเมล (ส่งให้กับพาร์ทเนอร์หลัก)
            label: "webSetting.bQ1",
            choices: ["common.thai", "common.english"],
            size: "",
          },
          NOTI_RECIPIENT_ORG: {
            id: "",
            //การรับแจ้งเตือนของมดกัต
            label: "webSetting.bQ2[0]",
            subLabel: "webSetting.bQ2[1]",
            choices: ["title.partner", "title.affiliate"],
            size: "",
          },
          NOTI_RECIPIENT_AFF: {
            id: "",
            //การรับการแจ้งเตือนจาก พาร์ทเนอร์หลัก ไปยัง หน่วยงานย่อย
            label: "webSetting.bQ3[0]",
            subLabel: "webSetting.bQ3[1]",
            //อีเมลกลางของหหน่วยงานย่อย
            choices: ["title.unitEntitiesCentralEmail"],
            size: "",
          },
          IS_NOTI_FROM_AFFILIATE_TO_PARTNER_REQUIRED: {
            id: "",
            //การรับการแจ้งเตือนจาก หน่วยงานย่อย ไปยัง พาร์ทเนอร์หลัก
            label: "webSetting.bQ4[0]",
            subLabel: "webSetting.bQ4[1]",
            //[รับอีเมลแจ้งเตือน, ไม่รับอีเมลแจ้งเตือน]
            choices: ["action.receiveNoti", "action.notReceiveNoti"],
            size: "",
          },
        }
      },
      lifestyleQuestionnaire:{
        title: "webSetting.lifestyleQuestionnaire",
        logoUpload: false,
        containerType: "",
        questions: {
          title:{
            id: "",
            //ต้องการ เปิดหรือปิด ฟังก์ชันการทำแบบสอบถามไลฟ์สไตล์ของลูกค้า ? 
            label: "webSetting.cQ1",
            //["เปิดฟังก์ชันแบบสอบถาม (Default)", "ปิดฟังก์ชันแบบสอบถาม"]
            choices: ["action.enableQtn", "action.disableQtn"],
            size: "",
          },
          IS_LIFESTYLE_QUESTIONNAIRE_MANDATORY: {
            id: "",
            //หากตอบข้อ 1 (เปิด) จะบังคับหรือไม่บังคับให้ตอบแบบสอบถามไลฟ์สไตล์ ?
            label: "webSetting.cQ2",
            //["บังคับให้ทำแบบสอบถาม และมีการส่งอีเมลแจ้งเตือนแก่พาร์ทเนอร์หลัก", "ไม่บังคับให้ทำแบบสอบถาม และไม่มีการส่งอีเมลแจ้งเตือน (Default)"]
            choices: ["action.mandatoryQtn", "action.optionalQtn"],
            size: "",
          },
        }
      },
} as IWebConfig