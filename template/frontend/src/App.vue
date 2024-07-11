<template>
  <div :key="locale">
    <Toast autoZIndex />
    <RouterView :key="isForm" />
  </div>
</template>
<script lang="ts" setup>
import { watch, ref } from 'vue'

import Toast from 'primevue/toast'

import { useRoute } from 'vue-router'
const route = useRoute()

import { useI18n } from 'vue-i18n'
const { locale } = useI18n()

// Dayjs -----------------------------------------------------

import dayjs from 'dayjs'
import 'dayjs/locale/th'

// Set day.js locale
dayjs.locale(locale.value)

// Handle day.js locale change
watch(locale, () => dayjs.locale(locale.value))

// -----------------------------------------------------------

// Form ------------------------------------------------------

const isForm = ref<number>(0)

// Handle component refreshing on route change.
watch(
  () => route.meta.isForm,
  () => (isForm.value = +!!route.meta.isForm)
)

// ------------------------------------------------------------
</script>
