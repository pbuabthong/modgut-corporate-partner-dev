<template>
  <div>
    <Container :title="t('title.kits')" icon="fa-solid fa-vial">
      <FilterPanel @search="handleSearch" class="tw-mb-3" />
      <DataTable :data="kits" :headers="headers" :filters="filters" />
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'
import DataTable from '@/components/DataTable.vue'
import FilterPanel from '@/components/FilterPanel.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import headers from './configs/headers.json'
import Container from '@/components/Container.vue'
const kits = ref([])

// Handle filters
import { IFilters } from '@/types'
const filters = ref({ searches: [], limit: 0 } as IFilters)
const handleSearch = ({ searches, limit }: IFilters) => (filters.value = { searches, limit })
</script>
