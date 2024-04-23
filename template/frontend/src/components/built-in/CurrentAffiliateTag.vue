<template>
  <div
    v-if="affiliate"
    class="tw-bg-pri-950 tw-border tw-border-pri-950 tw-px-4 tw-py-2.5 xl:tw-w-auto tw-w-64 tw-rounded tw-text-white tw-font-medium tw-truncate"
  >
    {{ t('template', { th: affiliate.name_th, en: affiliate.name_en }) }}
    <span v-if="affiliate.location">({{ affiliate.location }})</span>
  </div>
</template>
<script lang="ts" setup>
import { accountAuthStore } from '@/stores/auth'
import { computed } from 'vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const affiliate = computed(() => accountAuthStore.affiliate)
</script>
