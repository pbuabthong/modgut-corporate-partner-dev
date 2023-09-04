<template>
  <div>
    <FilterPanel />
    <DataTable
      :data="customers"
      :headers="headers"
      v-model:selected="selected"
      dataKey="hn"
      selectable
    >
      <template #col(affiliate)="slotProps">
        <RichCell>
          <template #title>{{ slotProps.datatable.data.affiliate }}</template>
          <template #subtitle>{{ slotProps.datatable.data.location }}</template>
        </RichCell>
      </template>
      <template #action="slotProps">
        <div class="tw-text-right">
          <span
            v-if="checkSelected(slotProps.datatable.data.hn)"
            class="tw-mr-3 tw-text-slate-500 tw-text-xs"
          >
            <i class="fa-solid fa-check tw-mr-1"></i>
            <span>{{ t('common.selected') }}</span>
          </span>
          <button
            @click="toggleSelect(slotProps.datatable.data.hn)"
            :class="{
              'c-btn-sec-light': !checkSelected(slotProps.datatable.data.hn),
              'c-btn-slate': checkSelected(slotProps.datatable.data.hn),
            }"
            class="tw-px-4 tw-py-2 tw-rounded-lg tw-text-xs"
          >
            {{
              checkSelected(slotProps.datatable.data.hn) ? t('common.cancel') : t('common.select')
            }}
          </button>
        </div>
      </template>
    </DataTable>
    <div class="tw-flex tw-justify-between tw-items-center tw-mt-6">
      <Button
        @click="router.push({ name: 'register' })"
        buttonType="leftSlash"
        :label="t('common.previous')"
        icon="fa-solid fa-caret-left"
        rounded
        class="c-btn-slate"
      />
      <Button
        @click="router.push({ name: 'registerKit', query: { hn: selected?.hn } })"
        buttonType="rightSlash"
        :label="t('common.next')"
        icon="fa-solid fa-caret-right"
        rounded
        :disabled="!selected"
        class="c-btn-pri"
      />
    </div>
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

import { useRouter } from 'vue-router'
const router = useRouter()

import headers from './configs/headers.json'
const customers = ref<ICustomerExistingDT[]>([])
const selected = ref<ICustomerExistingDT | undefined>(undefined)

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

// Check if customer is selected
function checkSelected(hn: string) {
  return selected.value?.hn === hn
}

// Toggle select/unselect customer
function toggleSelect(hn: string) {
  if (checkSelected(hn)) return (selected.value = undefined)
  selected.value = customers.value.find((customer) => customer.hn === hn)
}
</script>
