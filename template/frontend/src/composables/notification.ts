import { ref } from 'vue'
import axios from 'axios'

import { INotification } from '@/types/notification'
import { NOTIFICATION_INIT_STATE } from '@/defaults/notification'

export function useNotification() {
  const openedNotification = ref(false)
  const notification = ref<INotification>({ ...NOTIFICATION_INIT_STATE })

  async function readAllNotification() {
    try {
      await axios.get('/api/notifications/mark-all-as-read')
      openedNotification.value = true
    } catch (error) {
      console.error(error)
    }
  }

  async function init() {
    try {
      const result = await axios.get('/api/notifications/api/unread_list')
      notification.value = result.data
      console.log(result.data)
    } catch (error) {
      console.error(error)
    }
  }
  init()

  return { notification, readAllNotification, openedNotification }
}
