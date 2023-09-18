<template>
  <div>
    <Container :title="t('title.kitsRegistered')" bordered>
      <FilterPanel @search="handleSearch" class="tw-mb-3" />
      <DataTable :data="kits" :headers="headers" :filters="filters">
        <template #action>
          <button class="c-btn-slate-light c-btn-square">
            <i class="fa-solid fa-clipboard-question"></i>
          </button>
          <button class="c-btn-slate-light c-btn-square">
            <i class="fa-solid fa-file-waveform"></i>
          </button>
        </template>
      </DataTable>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'
import DataTable from '@/components/DataTable.vue'
import FilterPanel from '@/components/FilterPanel.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { registeredKits as headers } from '../configs/headers.json'
import Container from '@/components/Container.vue'
const kits = ref([])

// Handle filters
import { IFilters } from '@/types'
const filters = ref({ searches: [], limit: 0 } as IFilters)
const handleSearch = ({ searches, limit }: IFilters) => (filters.value = { searches, limit })
</script>
