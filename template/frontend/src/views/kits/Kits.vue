<template>
  <div>
    <Container :title="t('title.kits')" icon="fa-solid fa-vial">
      <FilterPanel
        @search="handleSearch"
        :searchableFields="searchableFields"
        :isLoading="isLoading"
        class="tw-mb-3"
      />
      <DataTable
        :data="kits"
        :headers="headers"
        :filters="filters"
        :sortOrdering="sortOrderingMap"
        :isLoading="isLoading"
        fullscreen
      >
        <template #col(lab_number)="slotProps">
          <RichCell>
            <template #title>
              {{ slotProps.datatable.data.lab_number }}
            </template>
            <template #subtitle>{{ slotProps.datatable.data.hash_code }}</template>
          </RichCell>
        </template>
        <template #col(customer)="slotProps">
          <div>
            <div>{{ slotProps.datatable.data.hn }}</div>
            <div class="tw-text-slate-500 tw-text-sm">{{ slotProps.datatable.data.customer }}</div>
          </div>
        </template>
        <template #col(affiliate)="slotProps">
          <RichCell>
            <template #title>{{ t('template', slotProps.datatable.data.affiliate) }}</template>
            <template #subtitle>{{ slotProps.datatable.data.location }}</template>
          </RichCell>
        </template>
        <template #col(status)="slotProps">
          <StatusCell :data="slotProps.datatable.data" />
        </template>
        <template #col(register_date)="slotProps">
          {{ formatDate(slotProps.datatable.data.register_date) }}
        </template>
        <template #action="slotProps">
          <div class="tw-flex tw-justify-end tw-gap-2">
            <button
              @click="
                router.push({
                  name: 'kitInfo',
                  params: { code: slotProps.datatable.data.hash_code },
                })
              "
              v-tooltip.bottom="t('action.viewTestKit')"
              class="c-btn-slate-light c-btn-square tw-rounded-lg tw-shadow"
            >
              <i class="fa-solid fa-info-circle"></i>
            </button>
            <button
              @click="
                router.push({
                  name: 'kitInfo',
                  params: { code: slotProps.datatable.data.hash_code },
                  query: { section: 'report' },
                })
              "
              v-tooltip.bottom="t('action.viewReport')"
              :disabled="checkDisabledReportButton(slotProps.datatable.data)"
              class="c-btn-slate-light c-btn-square tw-rounded-lg tw-shadow"
            >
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
import StatusCell from './components/StatusCell.vue'

import { IFilters } from '@/types'
import { ITestKitDT } from '@/types/data'
import { formatDate } from '@/utils/date'
import { DEFAULT_LIMIT_SELECTED } from '@/defaults/filtering'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading()

// Kit Table -------------------------------------------------

import { useKitTable } from './composables/kitTable'
const { headers, searchableFields } = useKitTable()

// -----------------------------------------------------------

// Handle filters --------------------------------------------

const filters = ref<IFilters>({ searches: [], limit: DEFAULT_LIMIT_SELECTED })

function handleSearch({ searches, limit }: IFilters) {
  filters.value = { searches, limit }
  initTestKits()
}

// -----------------------------------------------------------

// DataTable sort --------------------------------------------

import { statusOrdering } from '@/defaults/sorting'

const sortOrderingMap = ref({
  status: statusOrdering,
})

// -----------------------------------------------------------

// Get kits --------------------------------------------------

import { getTestKits } from '@/modules/kit'

const kits = ref<ITestKitDT[]>([])

async function initTestKits() {
  kits.value = await getTestKits(filters.value)
  setLoading(false)
}
initTestKits()

// -----------------------------------------------------------

// Report Button ---------------------------------------------

import { accountAuthStore } from '@/stores/auth'

function checkDisabledReportButton(data: ITestKitDT) {
  const hasRightToForward = accountAuthStore.permissions.includes('forward_test_report')
  if (hasRightToForward) return !data.show_report2partner_date
  // Disabled for user that's not have 'forward_test_report' permission until show_report2partner_doctor_date is available
  return !data.show_report2partner_doctor_date
}

// -----------------------------------------------------------

</script>
