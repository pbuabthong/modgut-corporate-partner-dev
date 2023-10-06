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

import { ICustomer, ICustomerDT } from '@/types/data'
import headers from './configs/headers.json'
import Container from '@/components/Container.vue'

// Customers ------------------------------------------------

import axios from 'axios'
import { getFullname } from '@/utils/profile'

const customers = ref<ICustomerDT[]>([])

async function getCustomers() {
  const result = await axios.get('/api/customer_account/list')
  customers.value = (result.data as ICustomer[]).map((user) => ({
    id: user.id,
    hn: user.hn,
    fullname: getFullname(user),
    registered_kit_amount: user.registered_kit_amount,
    status: user.status,
  }))
}
getCustomers()

// ----------------------------------------------------------

// Handle filters
import { IFilters } from '@/types'
const filters = ref({ searches: [], limit: 0 } as IFilters)
const handleSearch = ({ searches, limit }: IFilters) => (filters.value = { searches, limit })
</script>
