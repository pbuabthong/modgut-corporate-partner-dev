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
      <FilterPanel @search="handleSearch" class="tw-mb-3" />
      <DataTable :data="accounts" :headers="headers" :filters="filters">
        <template #col(affiliate)="slotProps">
          <RichCell>
            <template #title>{{ slotProps.datatable.data.affiliate }}</template>
            <template #subtitle>{{ slotProps.datatable.data.location }}</template>
          </RichCell>
        </template>
        <template #action="slotProps">
          <div class="tw-flex tw-justify-end tw-gap-2">
            <button
              @click="
                router.push({ name: 'account', params: { id: slotProps.datatable.data.id } })
              "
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
import RichCell from '@/components/RichCell.vue'
import DataTable from '@/components/DataTable.vue'
import FilterPanel from '@/components/FilterPanel.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

import { IAccount, IAccountDT } from '@/types/data'
import headers from './configs/headers.json'
import Container from '@/components/Container.vue'
const accounts = ref<IAccountDT[]>([])

// Get accounts
// TODO: Remove mocked
import { getFullname } from '@/utils/profile'
import accountsMock from '@/mocks/accounts.json'
const result = accountsMock as IAccount[]
accounts.value = result.map((account) => ({
  id: account.id as number,
  fullname: getFullname(account),
  email: account.email,
  mobileile: account.mobile,
  affiliate: account.affiliate?.name,
  location: account.affiliate?.location,
  role: account.role,
}))

// Handle filters
import { IFilters } from '@/types'
const filters = ref({ searches: [], limit: 0 } as IFilters)
const handleSearch = ({ searches, limit }: IFilters) => (filters.value = { searches, limit })
</script>
