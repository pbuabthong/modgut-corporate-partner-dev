<template>
  <div class="tw-mt-6 tw-text-slate-500 tw-rounded-lg">
    <div class="tw-grid xl:tw-grid-cols-2 tw-gap-1">
      <div v-if="accountAuthStore.belong_admin_unit" class="tw-mb-3">
        <div class="tw-font-bold tw-text-slate-500 tw-mb-2">{{ t('title.partner') }}</div>
        Admin:
        {{ (maximumAccounts['Admin'] || 0) - (availableAccounts['Admin'] || 0) }}/{{
          maximumAccounts['Admin']
        }}
        {{ t('unit.account') }}
      </div>
      <div class="tw-mb-2 xl:tw-border-l xl:tw-border-0 tw-border-t tw-border-slate-200" v-if="affiliateName">
        <div class="xl:tw-pl-5 xl:tw-pt-0 tw-pt-5">
          <div class="tw-font-bold tw-text-slate-500 tw-mb-2">
            {{ affiliateName }}
          </div>
          <div class="tw-flex tw-flex-col tw-gap-1">
            <div v-for="(max, role) in maximumAccounts">
              <span v-if="role != 'Admin'">
                {{ role }}: {{ (max || 0) - (availableAccounts[role] || 0) }}/{{ max }}
                {{ t('unit.account') }}</span
              >
            </div>
          </div>
        </div>
      </div>
    </div>
    <div class="tw-font-medium tw-mt-3">
      {{ t('common.ps') }}: {{ t(`instruction.maximumAccounts`) }}
    </div>
  </div>
</template>
<script lang="ts" setup>
import { PropType } from 'vue'

import { IMaximumAccounts } from '@/types/data'
import { accountAuthStore } from '@/stores/auth'

defineProps({
  maximumAccounts: {
    type: Object as PropType<IMaximumAccounts>,
    required: true,
  },
  availableAccounts: {
    type: Object as PropType<{ [key: string]: number }>,
    required: true,
  },
  affiliateName: {
    type: String,
  },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()
</script>
