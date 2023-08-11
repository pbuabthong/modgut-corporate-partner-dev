<template>
  <div>
    <div class="tw-grid tw-grid-cols-12 tw-gap-6 tw-items-end">
      <InputBox
        v-model="searchText"
        type="floatLabel"
        id="searchText"
        :placeholder="t('template', { th: 'ค้นหา', en: 'Search' })"
        class="tw-col-span-12 sm:tw-col-span-6 xl:tw-col-span-8"
      />
      <InputBox
        v-model="limit"
        type="floatLabelDropdown"
        id="limit"
        :placeholder="t('template', { th: 'จำกัด', en: 'Limit' })"
        class="tw-col-span-12 sm:tw-col-span-3 xl:tw-col-span-2"
      />
      <div class="tw-col-span-12 sm:tw-col-span-3 xl:tw-col-span-2">
        <Button
          :label="t('template', { th: 'ค้นหา', en: 'Search' })"
          icon="pi pi-search"
          class="tw-w-full"
        />
      </div>
    </div>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const searchText = ref('')

import { DEFAULT_LIMIT_SELECTED } from '@/assets/default'
const limit = ref(DEFAULT_LIMIT_SELECTED)
</script>
