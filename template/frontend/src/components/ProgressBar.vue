<template>
    <div class="tw-mb-12 tw-pt-3 sm:tw-mx-12">
        <ProgressBar :value="value"></ProgressBar>
    </div>
  </template>
  <script lang="ts" setup>
  import ProgressBar from 'primevue/progressbar'
  
  import { useI18n } from 'vue-i18n'
  const { t } = useI18n()
  
  const props = defineProps({
    value: { type: Number, default: -1 },
  })
  
  </script>
  