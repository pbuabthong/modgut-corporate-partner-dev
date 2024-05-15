<template>
  <table class="tw-table-fixed tw-border-separate tw-border-spacing-y-6 tw-border-spacing-x-3">
    <tbody>
      <tr v-for="(config, key) in headers.editDisplay" width="12rem">
        <td class="tw-text-slate-500 sm:tw-min-w-[6rem] tw-text-left">
          {{ t(config.titleKey) }}
        </td>
        <span v-if="key == 'is_active'">
          <td
            v-if="data[key as keyof IAffiliate]"
            class="tw-flex tw-items-center tw-text-emerald-500"
          >
            <i class="fa-solid fa-check-circle fa-lg tw-mr-2"></i>
            Active
          </td>
          <td v-else class="tw-flex tw-items-center tw-text-rose-500">
            <i class="fa-solid fa-xmark-circle fa-lg tw-mr-2"></i>
            Inactive
          </td>
        </span>
        <td v-else-if="key == 'type'">
          {{ data[key as keyof IAffiliate] && t(`affiliateType.${data[key as keyof IAffiliate]}`) }}
        </td>
        <td v-else>
          {{ data[key as keyof IAffiliate] }}
        </td>
      </tr>
      <slot></slot>
    </tbody>
  </table>
</template>
<script setup lang="ts">
import { PropType } from 'vue'

import headers from '../configs/headers.json'
import { IAffiliate } from '@/types/data'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

defineProps({
  data: { type: Object as PropType<IAffiliate>, required: true },
})
</script>
