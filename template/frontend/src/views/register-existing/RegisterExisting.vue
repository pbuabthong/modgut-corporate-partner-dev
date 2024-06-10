<template>
  <div class="tw-flex tw-justify-between tw-items-center tw-mb-8">
    <div class="sm:tw-text-2xl tw-text-xl tw-font-medium tw-mr-6">
      {{ t('instruction.chooseRegisterAccount') }}
    </div>
    <CurrentRegistrationInfo />
  </div>
  <div>
    <FilterPanel @search="handleSearch" :isLoading="isLoading" class="tw-mb-3" />
    <DataTable
      v-model:selected="selected"
      :data="customers"
      dataKey="hn"
      :headers="headers"
      :filters="filters"
      :sortOrdering="sortOrderingMap"
      :sortKeysForValue="sortKeysForValue"
      :isLoading="isLoading"
      :actionHeader="t('action.action')"
      selectable
      fullscreen
    >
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
        <div class="tw-grid tw-grid-cols-12 tw-gap-4">
          <div class="tw-col-span-2 tw-flex tw-items-center tw-justify-center tw-align-middle">
            <i
              class="tw-text-lg"
              :class="{
                'fa-solid fa-circle-check': slotProps.datatable.data.status !== 'Not Consented',
                'fa-solid fa-circle-xmark': slotProps.datatable.data.status === 'Not Consented',
                'tw-text-green-500': slotProps.datatable.data.status !== 'Not Consented',
                'tw-text-red-500': slotProps.datatable.data.status === 'Not Consented',
              }"
            ></i>
          </div>
          <div class="tw-col-span-10">
            <div
              :class="{
                'tw-text-green-500': slotProps.datatable.data.status !== 'Not Consented',
                'tw-text-red-500': slotProps.datatable.data.status === 'Not Consented',
              }"
            >
              {{
                slotProps.datatable.data.status === 'Not Consented'
                  ? t('title.notConsented')
                  : t('title.consented')
              }}
            </div>
            <div
              v-if="slotProps.datatable.data.status !== 'Not Consented'"
              class="tw-text-slate-400 tw-text-xs"
            >
              {{ formatConsentType(slotProps.datatable.data.status) }}
            </div>
          </div>
        </div>
      </template>
      <template #col(account_type)="slotProps">
        <p v-if="slotProps.datatable.data.account_type == 'minor'">{{ t('title.minor') }}</p>
        <p v-else>{{ t('title.adult') }}</p>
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
              checkSelected(slotProps.datatable.data.id) ? t('common.cancel') : t('common.select')
            }}
          </button>
        </div>
      </template>
    </DataTable>
    <div class="tw-flex tw-justify-between tw-items-center tw-mt-6">
      <Button
        @click="handleGoBack()"
        buttonType="leftSlash"
        :label="t('common.previous')"
        icon="fa-solid fa-caret-left"
        rounded
        class="c-btn-slate"
      />
      <div class="tw-flex tw-items-center tw-gap-3">
        <div v-if="selected" class="tw-text-slate-500">
          {{ t('common.selecting') }} {{ selected?.fullname }} (ID: {{ selected?.id }})
        </div>
        <Button
          @click="handleSuccessfulLeave"
          buttonType="rightSlash"
          :label="t('common.next')"
          icon="fa-solid fa-caret-right"
          rounded
          :disabled="!selected"
          class="c-btn-pri"
        />
      </div>
    </div>
  </div>
</template>
<script lang="ts" setup>
import { ref, watch } from 'vue'

import axios from 'axios'

import { ICustomerExistingDT } from '@/types/data'
import { DEFAULT_FILTERS } from '@/defaults/filtering'

import FilterPanel from '@/components/FilterPanel.vue'
import DataTable from '@/components/DataTable.vue'
import RichCell from '@/components/RichCell.vue'
import CurrentRegistrationInfo from '@/views/register/components/CurrentRegistrationInfo.vue'

import { useI18n } from 'vue-i18n'
const { t, locale: currentLocale } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading()

// Existing Customer Table --------------------------------

import { useExistingCustomerTable } from './composables/existingCustomerTable'
const { headers } = useExistingCustomerTable()

// --------------------------------------------------------

// Handle filters -----------------------------------------

const filters = ref<IFilters>({ ...DEFAULT_FILTERS })

const replacedValues = [
  ['Client Application', 'client_app'],
  ['SMS', 'partner_sms'],
  ['E-Mail', 'partner_email'],
  ['Paper-based', 'partner_paper'],
]

function handleSearch({ searches, limit }: IFilters) {
  filters.value = { searches: replaceSearchTexts(searches, replacedValues), limit }
  initExistingCustomers()
}

// --------------------------------------------------------

// Customers ----------------------------------------------

import { accountAuthStore } from '@/stores/auth'
import { clearCustomerStore } from '@/stores/customer'
import { clearRegistrationStoreAndPersist } from '@/stores/kit'

import { useCustomer } from '@/composables/customer'
const { formatExistingCustomerDT, getCustomers } = useCustomer()

const customers = ref<ICustomerExistingDT[]>([])
const selected = ref<ICustomerExistingDT | undefined>(undefined)

async function initExistingCustomers() {
  clearCustomerStore()
  clearRegistrationStoreAndPersist()
  try {
    const result = await getCustomers(filters.value, accountAuthStore.affiliate?.id)
    customers.value = formatExistingCustomerDT(result)
  } catch (error) {
    // TODO: Handle error
    console.error(error)
  } finally {
    setLoading(false)
  }
}
initExistingCustomers()

// --------------------------------------------------------

// Select Customer ----------------------------------------

// Check if customer is selected
function checkSelected(id: number) {
  return selected.value?.id === id
}

// Toggle select/unselect customer
function toggleSelect(id: number) {
  if (checkSelected(id)) return (selected.value = undefined)
  selected.value = customers.value.find((customer) => customer.id === id)
}

// --------------------------------------------------------

// Unsaved changes -----------------------------------------

import { useDirty } from '@/composables/dirty'
const { setDirty, clearDirty } = useDirty()

import { refreshCustomerStore } from '@/stores/customer'

watch(selected, () => setDirty())

async function handleSuccessfulLeave() {
  clearDirty()
  // Set persistantly store the `customerIdentifierStore` in localStorage
  const cid = selected.value?.id
  if (!cid) return
  await refreshCustomerStore(cid)
  if (selected.value?.account_type == 'adult') {
    router.push({ name: 'registerKit', query: { cid, ...route.query } })
  } else {
    const params = { customer_id: selected.value?.id }
    const customerPermission = await axios.get('/api/partner-customer/is-permitted', { params })
    router.push({
      name: 'parentTypes',
      query: {
        cid,
        isActive: customerPermission.data.is_active,
        isPermitted: customerPermission.data.is_permitted,
        isParentPermitted: customerPermission.data.is_parent_permitted,
      },
    })
  }
}

// --------------------------------------------------------

// Go back to choose type of registration -----------------
function handleGoBack() {
  //Clear store data
  clearDirty
  router.push({ name: 'register', query: { htid: route.query.htid } })
}

// --------------------------------------------------------

// Consent --------------------------------------------------

const CONSENT_TYPE_DISPLAY = {
  client_app: t('title.consentClientApp'),
  partner_sms: t('title.consentPartnerSMS'),
  partner_email: t('title.consentPartnerEmail'),
  partner_paper: t('title.consentPartnerPaper'),
}

function formatConsentType(consentType: string) {
  return CONSENT_TYPE_DISPLAY[consentType as keyof typeof CONSENT_TYPE_DISPLAY]
}

// ----------------------------------------------------------

// Data Table Sorting ---------------------------------------

import { CONSENT_STATUS_ORDERING } from '@/defaults/sorting'
import { IFilters } from '@/types'
import { replaceSearchTexts } from '@/utils/filtering'

const sortOrderingMap = ref({
  status: CONSENT_STATUS_ORDERING,
  affiliate: [],
})

const sortKeysForValue = ref({
  affiliate: [currentLocale.value],
})

// ----------------------------------------------------------
</script>
