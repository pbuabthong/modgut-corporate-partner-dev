<template>
  <div>
    <Container notitle>
      <div
        class="tw-flex tw-flex-col sm:tw-w-auto tw-w-full tw-text-center tw-items-center tw-justify-center tw-text-2xl tw-h-screen tw-font-medium tw-text-slate-500"
      >
        <i class="fa-solid fa-file-circle-xmark fa-3x tw-pb-6"></i>
        <span> {{ t('empty.report') }}</span>
      </div>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { useI18n } from 'vue-i18n'
const { t } = useI18n()
import Container from '@/components/Container.vue'
</script>
