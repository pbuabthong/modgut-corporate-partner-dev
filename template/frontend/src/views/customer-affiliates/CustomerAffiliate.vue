<template>
  <div>
    <Container :title="t(profileType == 'minor' ? 'title.minorAffiliates' : 'title.customerAffiliates')">
      <DataTable :data="affiliates" :headers="headers" fullscreen>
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
            class="tw-flex tw-items-center"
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
import { PropType, ref, watch } from 'vue'

import DataTable from '@/components/DataTable.vue'
import Container from '@/components/Container.vue'
import RichCell from '@/components/RichCell.vue'

import { IRelatedAffiliateDT, ProfileType } from '@/types/data'
import headers from './configs/headers.json'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

defineProps({
  profileType: { type: String as PropType<ProfileType>, default: 'adult'}
})

// Customer Data --------------------------------------------

import { useCustomer } from '@/composables/customer'
const { formatRelatedAffiliatesDT } = useCustomer()

import { customerStore } from '@/stores/customer'

const affiliates = ref<IRelatedAffiliateDT[]>([])

watch(
  () => customerStore.value.id,
  () => (affiliates.value = formatRelatedAffiliatesDT(customerStore.value.affiliates)),
  { immediate: true }
)

// ----------------------------------------------------------

// Status Column --------------------------------------------

function getStatusClasses(isActive: boolean) {
  if (isActive) return { color: 'tw-text-emerald-500', icon: 'fa-circle-check' }
  return { color: 'tw-text-rose-500', icon: 'fa-circle-xmark' }
}

// ----------------------------------------------------------
</script>
