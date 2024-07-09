import { createI18n } from 'vue-i18n'

import messages from '@intlify/unplugin-vue-i18n/messages'

export default createI18n({
  legacy: false,
  locale: localStorage.getItem('locale') || 'th',
  fallbackLocale: 'en',
  messages,
})
