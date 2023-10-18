<template>
  <div>
    <Container :title="t('title.kits')" icon="fa-solid fa-vial">
      <FilterPanel @search="handleSearch" class="tw-mb-3" />
      <DataTable :data="kits" :headers="headers" :filters="filters">
        <template #col(customer)="slotProps">
          <div>
            <div>{{ slotProps.datatable.data.hn }}</div>
            <div class="tw-text-slate-500 tw-text-sm">{{ slotProps.datatable.data.customer }}</div>
          </div>
        </template>
        <template #col(affiliate)="slotProps">
          <RichCell>
            <template #title>{{ slotProps.datatable.data.affiliate }}</template>
            <template #subtitle>{{ slotProps.datatable.data.location }}</template>
          </RichCell>
        </template>
        <template #col(status)="slotProps">
          <StatusCell :data="slotProps.datatable.data" />
        </template>
        <template #col(received_date)="slotProps">
          {{ formatDate(slotProps.datatable.data.received_date) }}
        </template>
        <template #action>
          <div class="tw-flex tw-justify-end tw-gap-2">
            <button class="c-btn-slate-light c-btn-square tw-rounded-lg tw-shadow">
              <i class="fa-solid fa-clipboard-question"></i>
            </button>
            <button class="c-btn-slate-light c-btn-square tw-rounded-lg tw-shadow">
              <i class="fa-solid fa-file-waveform"></i>
            </button>
          </div>
        </template>
      </DataTable>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'

import RichCell from '@/components/RichCell.vue'
import DataTable from '@/components/DataTable.vue'
import FilterPanel from '@/components/FilterPanel.vue'
import Container from '@/components/Container.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { ITestKit, ITestKitDT } from '@/types/data'
import headers from './configs/headers.json'

// Get kits --------------------------------------------------

import { insertTestKitDT } from '@/modules/kit'

const kits = ref<ITestKitDT[]>([])

// TODO: Remove mocked
import kitsMock from '@/mocks/kits.json'
const result = kitsMock as ITestKit[]
kits.value = insertTestKitDT(result)

// -----------------------------------------------------------

// Handle filters
import { IFilters } from '@/types'
import { formatDate } from '@/utils/date'
import StatusCell from './components/StatusCell.vue'
const filters = ref({ searches: [], limit: 0 } as IFilters)
const handleSearch = ({ searches, limit }: IFilters) => (filters.value = { searches, limit })
</script>
