import dayjs from 'dayjs'
import { DEFAULT_DATE_DISPLAY_FORMAT } from '@/assets/default'

export function formatDate(stringDate: string, format: string = DEFAULT_DATE_DISPLAY_FORMAT) {
  return dayjs(stringDate).format(format)
}
