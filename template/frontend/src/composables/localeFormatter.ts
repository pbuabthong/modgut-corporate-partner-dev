import { ILocaleLabel } from '@/types'

import { useI18n } from 'vue-i18n'

export function useLocaleFormatter() {
  const { t } = useI18n()

  // Format a locale label, which can be a string or an object with a template and values.
  // For string: just translate it as a key.
  // For object: translate the template with the values.
  function formatLocaleLabel(localeLabel: string | ILocaleLabel) {
    if (typeof localeLabel === 'string') return t(localeLabel)
    else return t('template', { ...localeLabel })
  }

  return { formatLocaleLabel }
}
