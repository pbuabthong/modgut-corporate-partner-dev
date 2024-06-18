<template>
  <div>
    <TitleBox :title="t('title.dataBeforeChange')" backgroundClass="tw-bg-pri-900 tw-text-white" />
    <DataBeforeChange class="tw-w-full" :data="data">
      <tr v-if="siteAdmin?.id">
        <td class="tw-text-slate-500 sm:tw-min-w-[6rem] tw-text-left">
          {{ t('title.siteAdmin') }}
        </td>
        <td class="tw-w-auto">
          <SiteAdminButton :data="siteAdmin" />
        </td>
      </tr>
    </DataBeforeChange>
    <hr class="tw-my-6" />
    <MaximumAccounts
      :maximumAccounts="maximumAccounts"
      :availableAccounts="availableAccounts"
      :affiliateName="t('template', { en: data.name_en, th: data.name_th })"
      noAdmin
    />
  </div>
</template>
<script lang="ts" setup>
import { PropType } from 'vue'

import TitleBox from '@/components/TitleBox.vue'
import DataBeforeChange from './DataBeforeChange.vue'
import SiteAdminButton from './SiteAdminButton.vue'
import MaximumAccounts from '@/views/account-form/components/MaximumAccounts.vue'

import { IAccount, IAffiliate, IMaximumAccounts } from '@/types/data'

defineProps({
  data: { type: Object as PropType<IAffiliate>, required: true },
  siteAdmin: { type: Object as PropType<IAccount>, required: true },
  maximumAccounts: { type: Object as PropType<IMaximumAccounts>, required: true },
  availableAccounts: { type: Object as PropType<IMaximumAccounts>, required: true },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()
</script>
