<template>
  <div>
    <FilterPanel />
    <DataTable :data="customers" :headers="headers">
      <template #col(affiliate)="slotProps">
        <RichCell>
          <template #title>{{ slotProps.datatable.data.affiliate }}</template>
          <template #subtitle>{{ slotProps.datatable.data.location }}</template>
        </RichCell>
      </template>
      <template #action="slotProps">
        <div class="tw-text-right">
          <button class="c-btn-pri tw-px-4 tw-py-2 tw-rounded-lg tw-text-xs">{{ t('common.select') }}</button>
        </div>
      </template>
    </DataTable>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'
import { ICustomerExistingDT } from '@/types/data'

import FilterPanel from '@/components/FilterPanel.vue'
import DataTable from '@/components/DataTable.vue'
import RichCell from '@/components/RichCell.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import headers from './configs/headers.json'
const customers = ref<ICustomerExistingDT[]>([])

// TODO replace with real data
import customersMock from '@/mocks/customers.json'
import { getFullname } from '@/utils/profile'
customers.value = customersMock.map((customer) => ({
  hn: customer.hn,
  fullname: getFullname(customer),
  affiliate: customer.affiliate.name,
  location: customer.affiliate.location,
  registeredKitAmount: customer.registeredKitAmount,
}))
</script>
