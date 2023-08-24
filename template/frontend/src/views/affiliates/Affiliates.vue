<template>
  <div>
    <Container :title="t('title.affiliates')" icon="fa-solid fa-building">
      <template #headerRight>
        <Button
          @click="router.push({ name: 'addAffiliate' })"
          :label="t('action.addAffiliate')"
          icon="fa-solid fa-plus"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </template>
      <FilterPanel @search="handleSearch" class="tw-mb-3" />
      <DataTable :data="affiliates" :headers="headers" :filters="filters">
        <template #action="slotProps">
          <div class="tw-text-right">
            <button
              @click="router.push({ name: '', params: { id: slotProps.datatable.data.id } })"
              class="c-btn-slate-light tw-w-8 tw-h-8 tw-rounded-lg tw-shadow"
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
import DataTable from '@/components/DataTable.vue'
import FilterPanel from '@/components/FilterPanel.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

import headers from './configs/headers.json'
import Container from '@/components/Container.vue'
const affiliates = ref([])

// Handle filters
import { IFilters } from '@/types'
const filters = ref({ searches: [], limit: 0 } as IFilters)
const handleSearch = ({ searches, limit }: IFilters) => (filters.value = { searches, limit })
</script>
