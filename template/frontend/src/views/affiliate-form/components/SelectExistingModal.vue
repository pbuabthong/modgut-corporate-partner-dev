<template>
  <Dialog
    v-model:visible="confirming"
    modal
    :draggable="false"
    :closable="false"
    class="2xl:tw-w-3/4 lg:tw-w-3/4 sm:tw-w-4/5 tw-w-5/6"
  >
    <div class="tw-px-6">
      <div class="tw-border-b tw-mb-8 tw-pb-6">
        <Header class="tw-text-black" :title="t('action.selectExistingAccount')"></Header>
        <div class="tw-text-slate-600">
          ( {{ t('instruction.canSelectOnlySuperAdminAndAdmin') }} )
        </div>
      </div>
      <div class="tw-text-center">
        <DataTable
          :data="accounts"
          :headers="headers.accountTable"
          v-model:selected="selected"
          selectable
          :action-header="t('action.action')"
          :filters="filters"
          :rows="5"
        >
          <template #col(roles)="slotProps">
            <RichCell>
              <template #title>{{ slotProps.datatable.data.roles[0].display_role }}</template>
              <template #subtitle>{{ slotProps.datatable.data.roles[0].system_role }}</template>
            </RichCell>
          </template>
          <template #action="slotProps">
            <div class="tw-text-left">
              <div
                v-if="checkSelected(slotProps.datatable.data.id)"
                class="tw-text-slate-500 tw-text-xs tw-mb-1"
              >
                <i class="fa-solid fa-check tw-mr-1"></i>
                <span>{{ t('common.selected') }}</span>
              </div>
              <button
                @click="toggleSelect(slotProps.datatable.data.id)"
                :class="{
                  'c-btn-sec-light': !checkSelected(slotProps.datatable.data.id),
                  'c-btn-slate': checkSelected(slotProps.datatable.data.id),
                }"
                class="tw-px-4 tw-py-2 tw-rounded-lg tw-text-xs"
                v-tooltip="
                  !checkSelected(slotProps.datatable.data.id)
                    ? t('instruction.chooseAccountToRegis')
                    : ''
                "
              >
                {{
                  checkSelected(slotProps.datatable.data.id)
                    ? t('common.cancel')
                    : t('common.select')
                }}
              </button>
            </div>
          </template>
        </DataTable>
      </div>
      <div class="tw-flex tw-items-end tw-justify-end tw-gap-2 tw-mt-3 tw-pt-4">
        <Button
          @click="confirming = false"
          :label="t('common.close')"
          icon="fa-solid fa-xmark"
          rounded
          buttonType="rightSlash"
          class="c-btn-slate"
        />
        <Button
          @click="chooseAccount()"
          :label="t('common.next')"
          icon="fa-solid fa-caret-right"
          rounded
          buttonType="rightSlash"
          class="c-btn-pri"
          :disabled="!selected"
        />
      </div>
    </div>
  </Dialog>
</template>

<script setup lang="ts">
import { ref, watch, PropType } from 'vue'

import Dialog from 'primevue/dialog'
import DataTable from '@/components/DataTable.vue'
import RichCell from '@/components/RichCell.vue'
import Header from '@/components/Header.vue'

import { ROLE_IDS } from '@/modules/role'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useLoading } from '@/composables/loading'
const { setLoading } = useLoading()

import { useRoute } from 'vue-router'
const route = useRoute()

const props = defineProps({
  visible: { type: Boolean, default: false },
  unselect: { type: Boolean, default: false },
  selectedAccount: { type: Object as PropType<IAccount[]>, default: [] },
})

// Confirmation Modal
const confirming = ref(false)
watch(
  () => props.visible,
  () => {
    confirming.value = true
  }
)

// Unselect
watch(
  () => props.unselect,
  () => {
    selected.value = undefined
  }
)

// When user delete or edit account list
watch(
  () => props.selectedAccount,
  (oldVal, newVal) => {
    if (oldVal.length > newVal.length) removeUsedAccounts()
    else if (oldVal.length < newVal.length) {
      getNoAffAccountList(ROLE_IDS['Admin'])
      getNoAffAccountList(ROLE_IDS['Super Admin'])
    }
  }
)

// Select Customer ----------------------------------------

import headers from '../configs/headers.json'
import { IAccount, IAccountDT } from '@/types/data'
const accounts = ref<IAccountDT[]>([])
const selected = ref<IAccountDT | undefined>(undefined)

// Check if account is selected
function checkSelected(id: string) {
  return selected.value?.id === id
}

// Toggle select/unselect account
function toggleSelect(id: string) {
  if (checkSelected(id)) return (selected.value = undefined)
  selected.value = accounts.value.find((account) => account.id === id)
}

// Emit account and close modal
const emit = defineEmits(['account'])
function chooseAccount() {
  const selectedId = selected.value?.id
  const selectedAccount = accountsWithoutAffiliate.value.find(
    (account) => account.id === selectedId
  )
  if (selectedAccount) {
    emit('account', selectedAccount)
  }
  confirming.value = false
}

// --------------------------------------------------------

// Filter ---------------------------------

import { IFilters } from '@/types'
import { DEFAULT_LIMIT_SELECTED } from '@/defaults/filtering'

const filters = ref<IFilters>({ searches: [], limit: DEFAULT_LIMIT_SELECTED })

// ----------------------------------------

// Accounts -------------------------------
import { useAccount } from '@/composables/account'
import axios from 'axios'
const { insertAccountDT } = useAccount()

const accountsWithoutAffiliate = ref<IAccount[]>([])

async function getNoAffAccountList(roleId: number) {
  try {
    const response = await axios.get('/api/staff_account/list', { params: { role_id: roleId } })
    const accountsData: IAccount[] = response.data
    // Extract existing account IDs
    const existingIds = accountsWithoutAffiliate.value.map((account) => account.id)
    // Extract used account IDs
    const usedIds = props.selectedAccount.map((account) => account.id)
    // Filter out accounts with IDs that are not already in the array, not selected and not have affiliate
    const uniqueAccounts = accountsData.filter(
      (account) =>
        !existingIds.includes(account.id) && !account.affiliate && !usedIds.includes(account.id)
    )
    accountsWithoutAffiliate.value.push(...uniqueAccounts)
    // Update accounts value
    accounts.value = insertAccountDT(accountsWithoutAffiliate.value)
  } catch (error) {
    // TODO: handle error
    console.error('Error fetching account list:', error)
  } finally {
    setLoading(false)
  }
}

async function getNoAffAccount() {
  //TODO: get role id from backend
  if (route.name === 'addAffiliate') {
    await getNoAffAccountList(ROLE_IDS['Admin'])
    await getNoAffAccountList(ROLE_IDS['Super Admin'])
  }
}

getNoAffAccount()

// -----------------------------------------

async function removeUsedAccounts() {
  // Extract used account IDs
  const usedIds = props.selectedAccount.map((account) => account.id)
  // Filter out accounts with IDs that are not in the idsToRemove array
  accountsWithoutAffiliate.value = accountsWithoutAffiliate.value.filter(
    (account) => !usedIds.includes(account.id)
  )
  accounts.value = accounts.value.filter((account) => !usedIds.includes(account.id))
}
</script>
