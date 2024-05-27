import { INTER_CALL_CODE_CHOICES } from '@/assets/default'
import { PARTNER_TYPE_CHOICES } from '@/defaults/partner'
import { IPartnerForm } from '@/types/form'

interface IWebConfigQuestionGroup {
  title: string
  questions: { [key: string]: IWebConfigQuestion }
}

interface IWebConfigQuestion {
  label: string
  index: string
  subLabel?: string
  choices?: { label: string; value: any }[]
  subQuestions?: { [key: string]: IWebConfigQuestion }
  keyedChoices?: { [key: string]: { label: string; value: any } }
  answerKey?: string
}

export const partnerInfoFormConfig = {
  domain_slug: {
    dataKey: 'domain_slug',
    label: 'title.slug',
    type: 'text',
    span: 'tw-col-span-12',
    required: true,
    suffixAddon: '.modgut.com',
    helpText: 'instruction.slug',
    disabled: true,
  },
  type: {
    dataKey: 'type',
    label: 'title.type',
    type: 'dropdown',
    options: PARTNER_TYPE_CHOICES,
    span: 'tw-col-span-12',
    isI18n: true,
    required: true,
    disabled: true,
  },
  name_th: {
    dataKey: 'name_th',
    label: 'title.partnerNameTH',
    type: 'text',
    span: 'tw-col-span-12',
    required: false,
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
    type: 'dropdown',
    options: INTER_CALL_CODE_CHOICES,
    showFilter: true,
    span: 'xl:tw-col-span-5 tw-col-span-12',
  },
  primary_mobile: {
    dataKey: 'primary_mobile',
    label: 'title.mobile',
    type: 'text',
    span: 'xl:tw-col-span-7 tw-col-span-12',
    helpText: 'instruction.mobileWithoutZero',
  },
} as IPartnerForm

const setting = {
  title: 'webSetting.partnerCustomer',
  questions: {
    A1: {
      //การอนุญาตให้ระบบมดกัต ส่งแจ้งตือน (Notifications) ไปยังลูกค้าโรงพยาบาล
      label: 'webSetting.aQ1',
      index: '1.',
      subQuestions: {
        A1_1_is_order_noti_from_modgut_to_partner_customer_allowed: {
          //1 Notifications เกี่ยวกับการรับตัวอย่างเข้าแล็บ และการออกรายงานผลตรวจ
          label: 'webSetting.aQ1_1',
          index: '1.1',
          choices: [
            { label: 'common.allow', value: true },
            { label: 'common.notAllow', value: false },
          ],
          subQuestions: {
            A1_1_1_day2delay_send_report: {
              label: 'webSetting.aQ1_1_1',
              index: '1.1.1',
              keyedChoices: {
                sendReportImmediately: { label: 'action.sendReportImmediately', value: 0 },
                sendReportLater: { label: 'action.sendReportLater', value: 1 },
              },
            },
          },
        },
        A1_2_is_market_noti_from_modgut_to_partner_customer_allowed: {
          //2 Notifications เกี่ยวกับข้อมูลการตลาด และแนะนำผลิตภัณฑ์ของมดกัต
          label: 'webSetting.aQ1_2',
          index: '1.2',
          choices: [
            { label: 'common.allow', value: true },
            { label: 'common.notAllow', value: false },
          ],
        },
      },
    },
  },
} as IWebConfigQuestionGroup

const notification = {
  title: 'webSetting.notification',
  questions: {
    B1_email_notification_language: {
      //ภาษาที่ใช้ในการส่งแจ้งเตือนทางอีเมล (ส่งให้กับพาร์ทเนอร์หลัก)
      label: 'webSetting.bQ1',
      index: '1.',
      choices: [
        { label: 'common.thai', value: 'thai' },
        { label: 'common.english', value: 'english' },
      ],
    },
    B2_noti_recipient_org: {
      //การรับแจ้งเตือนของมดกัต
      label: 'webSetting.bQ2[0]',
      index: '2.',
      subLabel: 'webSetting.bQ2[1]',
      choices: [
        { label: 'title.partner', value: 'main_partner' },
        { label: 'title.affiliate', value: 'affiliate' },
      ],
      keyedChoices: {
        partnerEmail: { label: 'title.partnerEmail', value: true },
        otherEmail_B2_1: { label: 'title.otherEmail', value: false },
      },
      answerKey: 'B2_1_noti_from_modgut_to_partner_email',
    },
    B3_noti_from_partner_to_affiliate_email: {
      //การรับการแจ้งเตือนจาก พาร์ทเนอร์หลัก ไปยัง หน่วยงานย่อย
      label: 'webSetting.bQ3[0]',
      index: '3.',
      subLabel: 'webSetting.bQ3[1]',
      //อีเมลกลางของหหน่วยงานย่อย
      choices: [{ label: 'title.affiliatesCentralEmail', value: '' }],
    },
    B4_1_noti_from_affiliate_to_partner_required: {
      //การรับการแจ้งเตือนจาก หน่วยงานย่อย ไปยัง พาร์ทเนอร์หลัก
      label: 'webSetting.bQ4[0]',
      index: '4.',
      subLabel: 'webSetting.bQ4[1]',
      //[รับอีเมลแจ้งเตือน, ไม่รับอีเมลแจ้งเตือน]
      choices: [
        { label: 'action.receiveNotification', value: true },
        { label: 'action.notReceiveNotification', value: false },
      ],
      keyedChoices: {
        partnerEmail: { label: 'title.partnerEmail', value: true },
        otherEmail_B4_2: { label: 'title.otherEmail', value: false },
      },
      answerKey: 'B4_2_noti_from_affiliate_to_partner_email',
    },
  },
} as IWebConfigQuestionGroup

const questionnaire = {
  title: 'webSetting.questionnaire',
  questions: {
    C1_is_lifestyle_questionnaire_required: {
      //ต้องการ เปิดหรือปิด ฟังก์ชันการทำแบบสอบถามไลฟ์สไตล์ของลูกค้า ?
      label: 'webSetting.cQ1',
      index: '1.',
      //["เปิดฟังก์ชันแบบสอบถาม (Default)", "ปิดฟังก์ชันแบบสอบถาม"]
      choices: [
        { label: 'action.enableQtn', value: true },
        { label: 'action.disableQtn', value: false },
      ],
      subQuestions: {
        C1_1_is_lifestyle_questionnaire_mandatory: {
          //หากตอบข้อ 1 (เปิด) จะบังคับหรือไม่บังคับให้ตอบแบบสอบถามไลฟ์สไตล์ ?
          label: 'webSetting.cQ2',
          index: '1.1',
          //["บังคับให้ทำแบบสอบถาม และมีการส่งอีเมลแจ้งเตือนแก่พาร์ทเนอร์หลัก", "ไม่บังคับให้ทำแบบสอบถาม และไม่มีการส่งอีเมลแจ้งเตือน (Default)"]
          choices: [
            { label: 'action.mandatoryQtn', value: true },
            { label: 'action.optionalQtn', value: false },
          ],
        },
      },
    },
  },
} as IWebConfigQuestionGroup

export const webConfigFormConfig = { setting, notification, questionnaire }
