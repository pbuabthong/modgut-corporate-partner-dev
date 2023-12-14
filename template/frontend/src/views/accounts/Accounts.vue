<template>
  <div>
    <Container :title="t('title.accounts')" icon="fa-solid fa-user-doctor">
      <template #headerRight>
        <Button
          @click="router.push({ name: 'addAccount' })"
          :label="t('action.addAccount')"
          icon="fa-solid fa-user-plus"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </template>
      <FilterPanel @search="handleSearch" :isLoading="isLoading" class="tw-mb-3" />
      <DataTable
        :data="accounts"
        :headers="headers"
        :filters="filters"
        :isLoading="isLoading"
        fullscreen
      >
        <template #col(roles)="slotProps">
          <RichCell>
            <template #title>{{ slotProps.datatable.data.roles.display_roles[0] }}</template>
            <template #subtitle>{{ slotProps.datatable.data.roles.system_roles[0] }}</template>
          </RichCell>
        </template>
        <template #col(affiliate)="slotProps">
          <RichCell v-if="slotProps.datatable.data.affiliate">
            <template #title>{{ slotProps.datatable.data.affiliate }}</template>
            <template #subtitle>{{ slotProps.datatable.data.location }}</template>
          </RichCell>
          <span v-else>-</span>
        </template>
        <template #col(is_active)="slotProps">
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
        <template #col(contact)="slotProps">
          <RichCell
            v-if="slotProps.datatable.data.email || slotProps.datatable.data.account_mobile"
          >
            <template #title>{{ slotProps.datatable.data.email }}</template>
            <template #subtitle>{{ slotProps.datatable.data.account_mobile }}</template>
          </RichCell>
          <span v-else>-</span>
        </template>
        <template #action="slotProps">
          <div class="tw-flex tw-justify-end tw-gap-2">
            <button
              @click="router.push({ name: 'account', params: { id: slotProps.datatable.data.id } })"
              class="c-btn-slate-light c-btn-square tw-rounded-lg tw-shadow"
            >
              <i class="fa-solid fa-address-card"></i>
            </button>
          </div>
        </template>
      </DataTable>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'

import Container from '@/components/Container.vue'
import RichCell from '@/components/RichCell.vue'
import DataTable from '@/components/DataTable.vue'
import FilterPanel from '@/components/FilterPanel.vue'

import { IAccountDT } from '@/types/data'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading()

// Accounts -------------------------------

import { useAccount } from '@/composables/account'
const { getAccountList, insertAccountDT } = useAccount()

import headers from './configs/headers.json'

const accounts = ref<IAccountDT[]>([])

async function initAccountList(limit: number = 50) {
  try {
    const result = await getAccountList(limit)
    accounts.value = insertAccountDT(result)
  } catch (error) {
    // TODO: handle error
    console.error(error)
  } finally {
    setLoading(false)
  }
}
initAccountList()

// -----------------------------------------

// Filter ----------------------------------

import { IFilters } from '@/types'

const filters = ref({ searches: [], limit: 0 } as IFilters)

const handleSearch = ({ searches, limit }: IFilters) => {
  filters.value = { searches, limit }
  initAccountList(limit)
}

// -----------------------------------------

// Column 'Status' -------------------------
function getStatusClasses(isActive: boolean) {
  if (isActive) return { color: 'tw-text-emerald-500', icon: 'fa-circle-check' }
  return { color: 'tw-text-rose-500', icon: 'fa-circle-xmark' }
}
// -----------------------------------------
</script>
