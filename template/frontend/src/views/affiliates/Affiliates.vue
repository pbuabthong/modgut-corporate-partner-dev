<template>
  <div>
    <Container :title="t('title.affiliates')" icon="fa-solid fa-building">
      <template #headerRight>
        <Button
          v-if="checkRightToAccess(['create_affiliate'])"
          @click="router.push({ name: 'addAffiliate' })"
          :label="t('action.addAffiliate')"
          icon="fa-solid fa-plus"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </template>
      <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
        {{ displayMessage.message }}
      </Message>
      <FilterPanel @search="handleSearch" :isLoading="isLoading" class="tw-mb-3" />
      <DataTable
        :data="affiliates"
        :headers="headers"
        :filters="filters"
        :isLoading="isLoading"
        fullscreen
      >
        <template #col(name_en)="slotProps">
          <RichCell>
            <template #title>
              {{
                t('template', {
                  th: slotProps.datatable.data.name_th,
                  en: slotProps.datatable.data.name_en,
                })
              }}
            </template>
            <template #subtitle>{{ slotProps.datatable.data.location }}</template>
          </RichCell>
        </template>
        <template #col(type)="slotProps">
          {{ t(`affiliateType.${slotProps.datatable.data.type}`) }}
        </template>
        <template #col(is_active)="slotProps">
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
        <template #action="slotProps">
          <div class="tw-flex tw-justify-end tw-gap-2">
            <button
              @click="
                router.push({
                  name: 'addAccount',
                  query: { affiliate: slotProps.datatable.data.id },
                })
              "
              v-tooltip.left="
                rightToCreateStaffAccount?
                  t('action.addAccount')
                  : t('instruction.noRightToAccess')
              "
              :disabled="!rightToCreateStaffAccount"
              class="c-btn-slate-light c-btn-square tw-rounded-lg tw-shadow"
            >
              <i class="fa-solid fa-user-plus"></i>
            </button>
            <button
              @click="
                router.push({ name: 'editAffiliate', params: { id: slotProps.datatable.data.id } })
              "
              v-tooltip.left="
                rightToEditAffiliate
                  ? t('action.editAffiliate')
                  : t('instruction.noRightToAccess')
              "
              :disabled="!rightToEditAffiliate"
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
import { computed, ref } from 'vue'

import Message from 'primevue/message'
import RichCell from '@/components/RichCell.vue'
import DataTable from '@/components/DataTable.vue'
import FilterPanel from '@/components/FilterPanel.vue'
import Container from '@/components/Container.vue'

import { IFilters } from '@/types'
import { IAffiliate } from '@/types/data'
import { replaceSearchTexts } from '@/utils/filtering'
import { DEFAULT_FILTERS, DEFAULT_STATUS_REPLACE_VALUES } from '@/defaults/filtering'
import { checkRightToAccess } from '@/utils/auth'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

// Affiliate Table ----------------------------------------

import { useAffiliateTable } from './composables/affiliateTable'
const { headers } = useAffiliateTable()

// --------------------------------------------------------

// Handle Filtering ---------------------------------------

const filters = ref<IFilters>({ ...DEFAULT_FILTERS })

function handleSearch({ searches, limit }: IFilters) {
  filters.value = { searches: replaceSearchTexts(searches, DEFAULT_STATUS_REPLACE_VALUES), limit }
  initAffiliateList()
}

// --------------------------------------------------------

// Access Right -------------------------------------------

const rightToCreateStaffAccount = computed(() => checkRightToAccess(['create_staff_account']))
const rightToEditAffiliate = computed(() => checkRightToAccess(['edit_affiliate']))

// --------------------------------------------------------

// Affiliates ---------------------------------------------

import { AxiosError } from 'axios'

import { useAffiliate } from '@/composables/affiliate'
const { getAffiliates, setAffiliateOptions } = useAffiliate()

const affiliates = ref<IAffiliate[]>([])

async function initAffiliateList() {
  try {
    affiliates.value = await getAffiliates(filters.value)
    setAffiliateOptions(affiliates.value)
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    }
    displayMessage.value.isShown = true
  } finally {
    setLoading(false)
  }
}
initAffiliateList()

// --------------------------------------------------------

// Column 'Status' ----------------------------------------

function getStatusClasses(isActive: boolean) {
  if (isActive) return { color: 'tw-text-emerald-500', icon: 'fa-circle-check' }
  return { color: 'tw-text-rose-500', icon: 'fa-circle-xmark' }
}

// --------------------------------------------------------
</script>
