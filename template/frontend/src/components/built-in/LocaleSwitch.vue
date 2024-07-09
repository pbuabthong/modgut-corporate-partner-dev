<template>
  <div>
    <button
      @click="changeLocale"
      v-tooltip.bottom="t('navbar.localeTooltip')"
      :class="{ 'c-btn-white-outline': dark, 'c-btn-pri-outline': !dark }"
      class="c-btn tw-rounded-full tw-text-xs tw-font-medium tw-px-4 tw-py-2 tw-flex tw-items-center"
    >
      <span>{{ currentLocale }}</span>
      <span class="tw-mx-2">
        <i class="fa-solid fa-arrow-right-arrow-left -tw-ml-0.5"></i>
      </span>
      <span>{{ oppositeLocale }}</span>
    </button>
  </div>
</template>
<script lang="ts" setup>
import { computed } from 'vue'

defineProps({
  dark: { type: Boolean, default: false },
})

import { useI18n } from 'vue-i18n'
const { t, locale } = useI18n()

import { useDirty } from '@/composables/dirty'
const { isCurrentRouteDirty, askConfirmation } = useDirty()

import i18n from '@/i18n'

const currentLocale = computed(() => (locale.value === 'th' ? 'ไทย' : 'ENG'))
const oppositeLocale = computed(() => (locale.value === 'th' ? 'ENG' : 'ไทย'))

// Function: Change current locale to the opposite one and save it to localStorage
const SUPPORTED_LOCALES = ['en', 'th']
function changeLocale() {
  let toLocale = locale.value === 'en' ? 'th' : 'en'
  if (!SUPPORTED_LOCALES.includes(locale.value)) toLocale = 'en'
  // Check dirty before changing locale
  if (!isCurrentRouteDirty.value || (isCurrentRouteDirty.value && askConfirmation())) {
    localStorage.setItem('locale', toLocale)
    locale.value = toLocale
    // Update global i18n locale
    i18n.global.locale.value = toLocale
  }
}
</script>
