<template>
  <div :key="locale">
    <RouterView :key="isForm" />
  </div>
</template>
<script lang="ts" setup>
import { watch, ref } from 'vue'
import { useRoute } from 'vue-router'
const route = useRoute()
// Handle component refreshing on route change.
const isForm = ref<number>(0)
watch(
  () => route.meta.isForm,
  () => (isForm.value = +!!route.meta.isForm)
)

import { useI18n } from 'vue-i18n'
const { locale } = useI18n()
</script>
