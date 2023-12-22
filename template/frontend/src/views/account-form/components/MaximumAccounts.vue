<template>
  <div class="tw-mt-6 tw-text-slate-500">
    <div class="tw-font-medium tw-mb-1">
      {{ t('common.ps') }}: {{ t(`instruction.maximumAccounts`) }}
    </div>
    <div class="tw-grid tw-grid-cols-2 tw-gap-1">
      <div v-for="(max, role) in maximumAccounts">
        {{ role }}: {{ (max || 0) - (availableAccounts[role] || 0) }}/{{ max }}
        {{ t('unit.account') }}
      </div>
    </div>
  </div>
</template>
<script lang="ts" setup>
import { PropType } from 'vue'
import { IMaximumAccounts } from '@/types/data'

defineProps({
  maximumAccounts: {
    type: Object as PropType<IMaximumAccounts>,
    required: true,
  },
  availableAccounts: {
    type: Object as PropType<{[key: string]: number}>,
    required: true,
  },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()
</script>
