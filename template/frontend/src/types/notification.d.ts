import { ILocaleLabel } from './index'

interface INotificationData {
  th: string
  en: string
  [key: string]: any
}

interface INotificationItem {
  id: number
  data: INotificationData
  timestamp: string
}

export interface INotification {
  unread_count: number
  unread_list: INotificationItem[]
}
