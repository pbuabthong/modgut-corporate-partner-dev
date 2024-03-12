import { ILocaleLabel } from './index'

interface INotificationData {
  th: string
  en: string
  [key: string]: any
}

export interface INotificationItem {
  id: number
  data: INotificationData
  timestamp: string
  unread: boolean
}

export interface INotification {
  count: number
  list: INotificationItem[]
}
