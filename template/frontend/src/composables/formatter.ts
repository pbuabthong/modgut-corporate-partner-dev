import { useI18n } from 'vue-i18n'

export function useFormatter() {
  const { t } = useI18n()

  function appendNameTitle(
    fullname: string | null | undefined,
    titleI18n: string | null | undefined
  ) {
    if (!fullname) return ''
    return titleI18n ? `${t(titleI18n)} ${fullname}` : fullname
  }

  return { appendNameTitle }
}
