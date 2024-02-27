<template>
  <div>
    <Container :title="t('title.customerAffiliates')">
      <DataTable :data="customers" :headers="headers" :isLoading="isLoading" fullscreen>
        <template #col(hn)="slotProps">
          {{ slotProps.datatable.data.hn }}
        </template>
        <template #col(affiliate)="slotProps">
          <RichCell>
            <template #title>{{ t('template', slotProps.datatable.data.affiliate) }}</template>
            <template #subtitle>{{ slotProps.datatable.data.location }}</template>
          </RichCell>
        </template>
        <template #col(status)="slotProps">
          <div
            :class="getStatusClasses(slotProps.datatable.data.is_active)?.color"
            class="tw-flex tw-items-center tw-capitalize"
          >
            <i
              :class="getStatusClasses(slotProps.datatable.data.is_active)?.icon"
              class="fa-solid tw-mr-1"
            ></i>
            <span>{{ slotProps.datatable.data.is_active ? 'Active' : 'Inactive' }}</span>
          </div>
        </template>
      </DataTable>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'

import DataTable from '@/components/DataTable.vue'
import Container from '@/components/Container.vue'
import RichCell from '@/components/RichCell.vue'

import { IRelatedAffiliateDT } from '@/types/data'
import headers from './configs/headers.json'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRoute } from 'vue-router'
const route = useRoute()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading()

// Customer Data --------------------------------------------

import { useCustomer } from '@/composables/customer'
const { getCustomerInfo, formatRelatedAffiliatesDT } = useCustomer()

const customers = ref<IRelatedAffiliateDT[]>([])

async function initCustomers() {
  try {
    const result = await getCustomerInfo(parseInt(route.params.id as string))
    customers.value = formatRelatedAffiliatesDT(result.affiliates)
  } catch (error) {
    // TODO: handle error
    console.error(error)
  } finally {
    setLoading(false)
  }
}
initCustomers()

// ----------------------------------------------------------

// Status Column --------------------------------------------

function getStatusClasses(isActive: boolean) {
  if (isActive) return { color: 'tw-text-emerald-500', icon: 'fa-circle-check' }
  return { color: 'tw-text-rose-500', icon: 'fa-circle-xmark' }
}

// ----------------------------------------------------------
</script>
