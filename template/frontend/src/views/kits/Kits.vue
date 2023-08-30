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
          <div
            v-if="isEstimatedStatus(slotProps.datatable.data.status)"
            :class="getEstimatedClasses(slotProps.datatable.data.estimate_date).color"
            class="tw-flex tw-items-center"
          >
            <div>
              <div class="tw-font-medium">{{ slotProps.datatable.data.status }}</div>
              <div class="tw-text-sm">
                {{
                  t('instruction.reportDateDiff', {
                    diff: getEstimatedDiff(slotProps.datatable.data.estimate_date),
                  })
                }}
              </div>
            </div>
          </div>
          <div v-else>{{ slotProps.datatable.data.status }}</div>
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

import { getFullname } from '@/utilities/profile'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { ITestKit, ITestKitDT } from '@/types/data'
import headers from './configs/headers.json'
import Container from '@/components/Container.vue'
const kits = ref<ITestKitDT[]>([])

// Get kits
// TODO: Remove mocked
import kitsMock from '@/mocks/kits.json'
const result = kitsMock as ITestKit[]
kits.value = result.map((kit) => ({
  labNumber: kit.labNumber,
  hn: kit.customer.hn,
  customer: getFullname(kit.customer),
  affiliate: kit.affiliate.name,
  location: kit.affiliate.location,
  status: kit.status,
  receivedDate: kit.received_date,
  estimateDate: kit.estimate_date,
}))

// Status
import { ESTIMATED_STATUSES } from '@/assets/default'
// Check if status use estimated date
function isEstimatedStatus(status: string) {
  return ESTIMATED_STATUSES.includes(status)
}
// Get classes for each estimated range of time
import dayjs from 'dayjs'
// Get estimated report date difference
function getEstimatedDiff(estimateDate: string) {
  const estimate = dayjs(estimateDate)
  const today = dayjs()
  const diff = estimate.diff(today, 'day')
  return diff
}
function getEstimatedClasses(estimateDate: string) {
  const diff = getEstimatedDiff(estimateDate)
  if (diff <= 3) return { color: 'tw-text-rose-500' }
  if (diff <= 10) return { color: 'tw-text-amber-500' }
  else return { color: '' }
}

// Handle filters
import { IFilters } from '@/types'
import { formatDate } from '@/utilities/date'
const filters = ref({ searches: [], limit: 0 } as IFilters)
const handleSearch = ({ searches, limit }: IFilters) => (filters.value = { searches, limit })
</script>
