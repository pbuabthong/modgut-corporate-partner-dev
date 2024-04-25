<template>
  <table class="tw-table-fixed tw-border-separate tw-border-spacing-y-6 tw-border-spacing-x-3">
    <tbody>
      <tr v-for="(value, key) in data" width="12rem">
        <td class="tw-text-slate-500 sm:tw-min-w-[6rem] tw-text-left">
          {{ t((headers.editDisplay as any)[key].titleKey) }}
        </td>
        <span v-if="key == 'is_active'">
          <td v-if="value" class="tw-flex tw-items-center tw-text-emerald-500">
            <i class="fa-solid fa-check-circle fa-lg tw-mr-2"></i>
            Active
          </td>
          <td v-else class="tw-flex tw-items-center tw-text-rose-500">
            <i class="fa-solid fa-xmark-circle fa-lg tw-mr-2"></i>
            Inactive
          </td>
        </span>
        <td v-else-if="key == 'type'">
          {{ t(`affiliateType.${value}`) }}
        </td>
        <td v-else>
          {{ value }}
        </td>
      </tr>
      <tr>
        <td class="tw-text-slate-500 sm:tw-min-w-[6rem] tw-text-left">
          {{ t('title.siteAdmin') }}
        </td>
        <td class="tw-w-auto"><SiteAdminButton></SiteAdminButton></td>
      </tr>
    </tbody>
  </table>
</template>

<script setup lang="ts">
import SiteAdminButton from './SiteAdminButton.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import headers from '../configs/headers.json'

defineProps({
  data: { type: Object },
})
</script>
