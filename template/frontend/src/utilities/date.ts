import dayjs from 'dayjs'

export function formatDate(stringDate: string, format: string = 'DD/MM/YYYY') {
  return dayjs(stringDate).format(format)
}
