<template>
  <div class="tw-text-center tw-py-6">
    <div
      v-if="isError"
      class="tw-flex tw-items-center tw-justify-center tw-gap-3 tw-text-slate-400"
    >
      <i class="fa-solid fa-circle-exclamation fa-3x"></i>
      <span>{{ t('error.cannotLoadData') }}</span>
    </div>
    <template v-else>
      <ProgressSpinner strokeWidth="4" animaitonDuration="1s" class="tw-w-16 tw-h-16" />
      <div class="tw-mt-2 tw-text-slate-500">{{ label || t('instruction.isLoading') }}</div>
    </template>
  </div>
</template>
<script lang="ts" setup>
import ProgressSpinner from 'primevue/progressspinner'

defineProps({
  label: { type: String },
  isError: { type: Boolean, default: false },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()
</script>
