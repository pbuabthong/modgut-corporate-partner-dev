import dayjs from 'dayjs'
import { DEFAULT_DATE_DISPLAY_FORMAT } from '@/assets/default'

export function formatDate(stringDate: string, format: string = DEFAULT_DATE_DISPLAY_FORMAT) {
  const formatted = dayjs(stringDate).format(format)
  return !stringDate || formatted === 'Invalid Date' ? undefined : formatted
}
