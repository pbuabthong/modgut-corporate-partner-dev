<template>
  <div>
    <Container
      :title="t('template', { th: 'ตัวอย่างคอนเทนเนอร์', en: 'Container Example' })"
      icon="fa-solid fa-box-open"
    >
      <Timeline :events="events" />
      <FilterPanel @search="handleSearch" class="tw-mb-3" />
      <DataTable :data="data" :headers="headers" :filters="filters">
        <template #action="slotProps">
          <div class="tw-text-right">
            <button
              @click="alert(slotProps.datatable.data.id)"
              class="c-btn-slate-light c-btn-square tw-rounded-lg tw-shadow"
            >
              <i class="fa-regular fa-pen-to-square"></i>
            </button>
          </div>
        </template>
      </DataTable>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'

import Container from '@/components/Container.vue'
import FilterPanel from '@/components/FilterPanel.vue'
import DataTable from '@/components/DataTable.vue'
import Timeline from '@/components/Timeline.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Data on the table
import mockTable from '@/mocks/DataTable.json'
const headers = ref(mockTable.headers)
const data = ref(mockTable.data)

// Handle filters
import { IFilters } from '@/types'
const filters = ref({ searches: [], limit: 0 } as IFilters)
const handleSearch = ({ searches, limit }: IFilters) => (filters.value = { searches, limit })

import mockTimeline from '@/mocks/Timeline.json'
const events = ref(mockTimeline)

const alert = (id: number) => {
  window.alert(id)
}
</script>
