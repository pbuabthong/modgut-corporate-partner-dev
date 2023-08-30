<template>
  <div>
    <Container :title="t('title.customers')" icon="fa-solid fa-users">
      <FilterPanel @search="handleSearch" class="tw-mb-3" />
      <DataTable :data="customers" :headers="headers" :filters="filters">
        <template #action="slotProps">
          <div class="tw-flex tw-justify-end tw-gap-2">
            <button class="c-btn-slate-light c-btn-square tw-rounded-lg tw-shadow">
              <i class="fa-solid fa-pen-to-square"></i>
            </button>
            <button
              v-if="slotProps.datatable.data.status === 'Consented'"
              class="c-btn-slate-light c-btn-square tw-rounded-lg tw-shadow"
            >
              <i class="fa-solid fa-vial"></i>
            </button>
            <button v-else class="c-btn-slate-light c-btn-square tw-rounded-lg tw-shadow">
              <i class="fa-solid fa-file-pdf"></i>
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

import { ICustomer, ICustomerDT } from '@/types/data'
import headers from './configs/headers.json'
import Container from '@/components/Container.vue'
const customers = ref<ICustomerDT[]>([])

// Get affiliates
// TODO: Remove mocked
import { getFullname } from '@/utilities/profile'
import customersMock from '@/mocks/customers.json'
const result = customersMock as ICustomer[]
customers.value = result.map((user) => ({
  hn: user.hn,
  fullname: getFullname(user),
  registeredKitAmount: user.registeredKitAmount,
  status: user.status,
}))

// Handle filters
import { IFilters } from '@/types'
const filters = ref({ searches: [], limit: 0 } as IFilters)
const handleSearch = ({ searches, limit }: IFilters) => (filters.value = { searches, limit })
</script>
