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
        <template #col(role)="slotProps">
          <RichCell>
            <template #title>{{ slotProps.datatable.data.role.display_role }}</template>
            <template #subtitle>{{ slotProps.datatable.data.role.system_role }}</template>
          </RichCell>
        </template>
        <template #col(affiliate)="slotProps">
          <RichCell>
            <template #title>{{ slotProps.datatable.data.affiliate }}</template>
            <template #subtitle>{{ slotProps.datatable.data.location }}</template>
          </RichCell>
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
import RichCell from '@/components/RichCell.vue'
import DataTable from '@/components/DataTable.vue'
import FilterPanel from '@/components/FilterPanel.vue'
import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

import { IAccountDT } from '@/types/data'
import headers from './configs/headers.json'
import Container from '@/components/Container.vue'
const accounts = ref<IAccountDT[]>([])

import { getAccountInfo } from '@/utils/auth'
import { getAccountList, insertAccountDT } from '@/modules/account'
const affiliate_id = ref<number>()
async function getAffiliateID() {
  const accountInfo = await getAccountInfo()
  affiliate_id.value = accountInfo.affiliate_id
  getAccountList(50, affiliate_id.value).then(
    (result) => (accounts.value = insertAccountDT(result))
  )
}

getAffiliateID()

// Handle filters
import { IFilters } from '@/types'
const filters = ref({ searches: [], limit: 0 } as IFilters)
const handleSearch = ({ searches, limit }: IFilters) => {
  filters.value = { searches, limit }
  getAccountList(limit, affiliate_id.value).then(
    (result) => (accounts.value = insertAccountDT(result))
  )
}
</script>
