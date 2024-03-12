import dayjs from 'dayjs'
import relativeTime from 'dayjs/plugin/relativeTime'

import { DEFAULT_DATE_DISPLAY_FORMAT } from '@/assets/default'

dayjs.extend(relativeTime)

export function formatDate(stringDate: string, format: string = DEFAULT_DATE_DISPLAY_FORMAT) {
  const formatted = dayjs(stringDate).format(format)
  return !stringDate || formatted === 'Invalid Date' ? undefined : formatted
}

export function getRelativeTime(stringDate: string) {
  return dayjs(stringDate).fromNow()
}
