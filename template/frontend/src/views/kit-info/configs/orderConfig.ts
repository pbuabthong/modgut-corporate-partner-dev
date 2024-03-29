import { ref } from 'vue'

import { ITimelineEvent } from '@/types'
import { ITestOrderForm } from '@/types/form'

export const config = {
  order_id: {
    dataKey: 'order_id',
    label: 'title.orderId',
    span: 'sm:tw-col-span-6 tw-col-span-12',
  },
  lab_number: {
    dataKey: 'lab_number',
    label: 'title.labNumber',
    type: 'text',
    span: 'sm:tw-col-span-6 tw-col-span-12',
  },
  received_date: {
    dataKey: 'received_date',
    type: 'date',
    label: 'date.received',
    span: 'sm:tw-col-span-4 tw-col-span-12',
  },
  show_report2partner_date: {
    dataKey: 'show_report2partner_date',
    type: 'date',
    label: 'date.genReport',
    span: 'sm:tw-col-span-4 tw-col-span-12',
  },
  show_report2partner_doctor_date: {
    dataKey: 'show_report2partner_doctor_date',
    type: 'date',
    label: 'date.sendReport2Partner',
    span: 'sm:tw-col-span-4 tw-col-span-12',
  },
} as ITestOrderForm

export const orderProcesses = ref<ITimelineEvent[]>([
  { title: 'status.kitRegister', subtitle: '', icon: 'fa-solid fa-id-card-clip' },
  { title: 'status.received', subtitle: '', icon: 'fa-solid fa-flask' },
  { title: 'status.sendReport2Partner', subtitle: '', icon: 'fa-solid fa-file-import' },
  { title: 'status.partnerReceivedReport', subtitle: '', icon: 'fa-solid fa-file-circle-check' },
])
