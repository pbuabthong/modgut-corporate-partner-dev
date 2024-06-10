<template>
  <div>
    <Container :title="t('title.customers')" icon="fa-solid fa-users">
      <FilterPanel @search="handleSearch" :isLoading="isLoading" class="tw-mb-3" />
      <DataTable
        :data="customers"
        :headers="headers"
        :filters="filters"
        :sortOrdering="sortOrderingMap"
        :sortKeysForValue="sortKeysForValue"
        :isLoading="isLoading"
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
        <template #col(number_of_registered_kit)="slotProps">
          <div class="tw-text-center">{{ slotProps.datatable.data.number_of_registered_kit }}</div>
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
          <div>
            <p v-if="!slotProps.datatable.data.parent_id">
              {{ t('title.kitAccountType.my') }}
            </p>
            <p v-else>{{ t('title.kitAccountType.family') }}</p>
          </div>
        </template>
        <template #action="slotProps">
          <div class="tw-flex tw-justify-end tw-gap-2">
            <button
              @click="
                router.push({ name: 'customerInfo', params: { id: slotProps.datatable.data.id } })
              "
              class="c-btn-slate-light c-btn-square tw-rounded-lg tw-shadow"
              v-tooltip.left="t('action.viewCustomerInfo')"
            >
              <i class="fa-solid fa-info-circle"></i>
            </button>
            <button
              v-if="slotProps.datatable.data.status === 'Not Consented'"
              @click="
                router.push({ name: 'consentTypes', query: { cid: slotProps.datatable.data.id } })
              "
              :disabled="checkDisabledConsentRequest(slotProps.datatable.data.affiliate.en)"
              v-tooltip.left="
                getNoRightTooltipMessage(slotProps.datatable.data.affiliate.en) ||
                t('action.consentGive')
              "
              class="c-btn-slate-light c-btn-square tw-rounded-lg tw-shadow"
            >
              <i class="fa-solid fa-file-pdf"></i>
            </button>
            <button
              v-else
              @click="
                router.push({
                  name: 'customerInfo',
                  params: { id: slotProps.datatable.data.id },
                  query: { section: 'kits' },
                })
              "
              class="c-btn-slate-light c-btn-square tw-rounded-lg tw-shadow"
              v-tooltip.left="t('action.viewRegisteredKits')"
            >
              <i class="fa-solid fa-vial"></i>
            </button>
          </div>
        </template>
      </DataTable>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { computed, ref } from 'vue'

import DataTable from '@/components/DataTable.vue'
import FilterPanel from '@/components/FilterPanel.vue'
import Container from '@/components/Container.vue'
import RichCell from '@/components/RichCell.vue'

import { ICustomerDT } from '@/types/data'
import { IFilters } from '@/types'
import { DEFAULT_FILTERS } from '@/defaults/filtering'
import { checkRightToAccess } from '@/utils/auth'
import { CONSENT_STATUS_ORDERING } from '@/defaults/sorting'
import { replaceSearchTexts } from '@/utils/filtering'

import { useI18n } from 'vue-i18n'
const { t, locale: currentLocale } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading()

// Customer Table -------------------------------------------

import { useCustomerTable } from './composables/customerTable'
const { headers } = useCustomerTable()

// ----------------------------------------------------------

// Filters --------------------------------------------------

const filters = ref<IFilters>({ ...DEFAULT_FILTERS })

const replacedValues = [
  ['Client Application', 'client_app'],
  ['SMS', 'partner_sms'],
  ['E-Mail', 'partner_email'],
  ['Paper-based', 'partner_paper'],
]

function handleSearch({ searches, limit }: IFilters) {
  filters.value = { searches: replaceSearchTexts(searches, replacedValues), limit }
  initCustomers()
}

// ----------------------------------------------------------

// Customers ------------------------------------------------

import { useCustomer } from '@/composables/customer'
const { formatCustomerDT, getCustomers } = useCustomer()

const customers = ref<ICustomerDT[]>([])

async function initCustomers() {
  try {
    const result = await getCustomers(filters.value)
    customers.value = formatCustomerDT(result)
  } catch (error) {
    // TODO: handle error
    console.error(error)
  } finally {
    setLoading(false)
  }
}
initCustomers()

// ----------------------------------------------------------

// Consent --------------------------------------------------

import { accountAuthStore } from '@/stores/auth'

const CONSENT_TYPE_DISPLAY = {
  client_app: t('title.consentClientApp'),
  partner_sms: t('title.consentPartnerSMS'),
  partner_email: t('title.consentPartnerEmail'),
  partner_paper: t('title.consentPartnerPaper'),
}

const hasRightToRequestConsent = computed(() => checkRightToAccess(['create_test_kit']))

function formatConsentType(consentType: string) {
  return CONSENT_TYPE_DISPLAY[consentType as keyof typeof CONSENT_TYPE_DISPLAY]
}

function checkDisabledConsentRequest(customerAffiliateEN: string) {
  if (!hasRightToRequestConsent.value) return true
  // Check if the customer's affiliate and the user's affiliate are different
  return customerAffiliateEN !== accountAuthStore.affiliate?.name_en
}

function getNoRightTooltipMessage(customerAffiliateEN: string) {
  if (!accountAuthStore.affiliate) return t('instruction.noRightToAccess')
  if (hasRightToRequestConsent.value && customerAffiliateEN !== accountAuthStore.affiliate?.name_en)
    return t('instruction.noRightToRequestConsent')
  return
}

// ----------------------------------------------------------

// Data Table Sorting ---------------------------------------

const sortOrderingMap = ref({
  status: CONSENT_STATUS_ORDERING,
  affiliate: [],
})

const sortKeysForValue = ref({
  affiliate: [currentLocale.value],
})

// ----------------------------------------------------------
</script>
