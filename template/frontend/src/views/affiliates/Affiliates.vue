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
        <template #col(name)="slotProps">
          <RichCell>
            <template #title>{{ slotProps.datatable.data.name }}</template>
            <template #subtitle>{{ slotProps.datatable.data.location }}</template>
          </RichCell>
        </template>
        <template #col(status)="slotProps">
          <div
            :class="getStatusClasses(slotProps.datatable.data.status)?.color"
            class="tw-flex tw-items-center tw-capitalize"
          >
            <i
              :class="getStatusClasses(slotProps.datatable.data.status)?.icon"
              class="fa-solid tw-mr-1"
            ></i>
            <span>{{ slotProps.datatable.data.status }}</span>
          </div>
        </template>
        <template #action="slotProps">
          <div class="tw-flex tw-justify-end tw-gap-2">
            <button
              @click="
                router.push({
                  name: 'addAccount',
                  query: { affiliate: slotProps.datatable.data.id },
                })
              "
              class="c-btn-slate-light c-btn-square tw-rounded-lg tw-shadow"
            >
              <i class="fa-solid fa-user-plus"></i>
            </button>
            <button
              @click="
                router.push({ name: 'editAffiliate', params: { id: slotProps.datatable.data.id } })
              "
              class="c-btn-slate-light c-btn-square tw-rounded-lg tw-shadow"
            >
              <i class="fa-solid fa-edit"></i>
            </button>
          </div>
        </template>
      </DataTable>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'
import RichCell from '@/components/RichCell.vue'
import DataTable from '@/components/DataTable.vue'
import FilterPanel from '@/components/FilterPanel.vue'
import Container from '@/components/Container.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()
import axios from 'axios'
import { useRouter } from 'vue-router'
const router = useRouter()

import { IAffiliate, IAffiliateIdentifier } from '@/types/data'
import headers from './configs/headers.json'
const affiliates = ref<IAffiliate[]>([])
import { setAffiliates } from '../profile/configs/formConfig'
// Get affiliates
getAffiliateList()

async function getAffiliateList() {
  try {
    const result = await axios({
      method: 'GET',
      url: `/api/affiliate/affiliate_list`,
    })
    affiliates.value = (result.data as IAffiliate[]).map((affiliate) => ({
      id: affiliate.id,
      name: affiliate.name,
      location: affiliate.location,
      type: affiliate.type,
      email: affiliate.email,
      status: affiliate.status == true ? 'active' : 'inactive',
    }))
    setAffiliates(affiliates.value as IAffiliateIdentifier[])
  } catch (error) {
    // TODO: Handle error
    console.log(`Error getting affiliates.`)
  }
}

// Handle filters
import { IFilters } from '@/types'
const filters = ref({ searches: [], limit: 0 } as IFilters)
const handleSearch = ({ searches, limit }: IFilters) => (filters.value = { searches, limit })

// Column 'Status'
function getStatusClasses(status: string) {
  if (status === 'active') return { color: 'tw-text-emerald-500', icon: 'fa-circle-check' }
  if (status === 'inactive') return { color: 'tw-text-rose-500', icon: 'fa-circle-xmark' }
}
</script>
