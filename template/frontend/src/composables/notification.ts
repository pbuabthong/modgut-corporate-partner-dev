import { computed, ref } from 'vue'
import axios from 'axios'

import { INotification, INotificationItem } from '@/types/notification'
import { NOTIFICATION_INIT_STATE } from '@/defaults/notification'

export function useNotification() {
  const notification = ref<INotification>({ ...NOTIFICATION_INIT_STATE })

  const unreadNotification = computed<INotification>(() => {
    const list = notification.value.list.filter((item: INotificationItem) => item.unread)
    return { count: list.length, list }
  })
  const readNotification = computed<INotification>(() => {
    const list = notification.value.list.filter((item: INotificationItem) => !item.unread)
    return { count: list.length, list }
  })

  async function readAllNotification() {
    try {
      // If no unread notification, do nothing
      if (!unreadNotification.value.count) return
      // Mark all as read
      await axios.get('/api/notifications/mark-all-as-read')
      // Update `unread` flag and reset counter
      unreadNotification.value.list.forEach((item: INotificationItem) => (item.unread = false))
      unreadNotification.value.count = 0
    } catch (error) {
      console.error(error)
    }
  }

  async function init() {
    try {
      const result = await axios.get('/api/notifications/api/all_list')
      notification.value = {
        count: result.data.all_count,
        list: result.data.all_list,
      }
    } catch (error) {
      console.error(error)
    }
  }
  init()

  return { unreadNotification, readNotification, readAllNotification }
}
