<template>
  <div class="tw-py-12 tw-text-slate-500 tw-flex tw-items-center tw-justify-center tw-gap-2 tw-bg-slate-100 tw-rounded-lg">
    <i class="fa-solid fa-info-circle"></i>
    <div>{{ message || t('empty.default') }}</div>
  </div>
</template>
<script lang="ts" setup>
defineProps({
  message: { type: String, default: '' },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()
</script>
