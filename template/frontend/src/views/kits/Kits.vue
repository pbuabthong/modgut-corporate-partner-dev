<template>
  <div>
    <Container :title="t('title.kits')" icon="fa-solid fa-vial">
      <FilterPanel @search="handleSearch" :isLoading="isLoading" class="tw-mb-3" />
      <DataTable
        :data="kits"
        :headers="headers"
        :filters="filters"
        :sortOrdering="sortOrderingMap"
        :isLoading="isLoading"
        fullscreen
      >
        <template #col(lab_number)="slotProps">
          <RichCell>
            <template #title>
              {{ slotProps.datatable.data.lab_number }}
            </template>
            <template #subtitle>{{ slotProps.datatable.data.hash_code }}</template>
          </RichCell>
        </template>
        <template #col(customer)="slotProps">
          <div>
            <div>{{ slotProps.datatable.data.hn }}</div>
            <div class="tw-text-slate-500 tw-text-sm">{{ slotProps.datatable.data.customer }}</div>
          </div>
        </template>
        <template #col(affiliate)="slotProps">
          <RichCell>
            <template #title>{{ t('template', slotProps.datatable.data.affiliate) }}</template>
            <template #subtitle>{{ slotProps.datatable.data.location }}</template>
          </RichCell>
        </template>
        <template #col(status)="slotProps">
          <StatusCell :data="slotProps.datatable.data" />
        </template>
        <template #col(register_date)="slotProps">
          {{ formatDate(slotProps.datatable.data.register_date) }}
        </template>
        <template #action="slotProps">
          <div class="tw-flex tw-justify-end tw-gap-2">
            <button
              @click="
                router.push({
                  name: 'kitInfo',
                  params: { code: slotProps.datatable.data.hash_code },
                })
              "
              v-tooltip.bottom="t('action.viewTestKit')"
              class="c-btn-slate-light c-btn-square tw-rounded-lg tw-shadow"
            >
              <i class="fa-solid fa-info-circle"></i>
            </button>
            <button
              @click="
                router.push({
                  name: 'kitInfo',
                  params: { code: slotProps.datatable.data.hash_code },
                  query: { section: 'questionnaire' },
                })
              "
              v-tooltip.bottom="getQuestionnaireTooltip(slotProps.datatable.data)"
              :disabled="!partnerStore.C1_is_lifestyle_questionnaire_required"
              :class="getQuestionnaireButtonClass(slotProps.datatable.data)"
              class="c-btn-square tw-rounded-lg tw-shadow"
            >
              <i
                :class="
                  slotProps.datatable.data.questionnaire_status === 'finished'
                    ? 'fa-clipboard-check'
                    : 'fa-clipboard-question'
                "
                class="fa-solid"
              ></i>
            </button>
            <button
              @click="
                router.push({
                  name: 'kitInfo',
                  params: { code: slotProps.datatable.data.hash_code },
                  query: { section: 'report' },
                })
              "
              v-tooltip.bottom="t('action.viewReport')"
              :disabled="checkDisabledReportButton(slotProps.datatable.data)"
              class="c-btn-slate-light c-btn-square tw-rounded-lg tw-shadow"
            >
              <i class="fa-solid fa-file-waveform"></i>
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
import StatusCell from './components/StatusCell.vue'

import { IFilters } from '@/types'
import { ITestKitDT } from '@/types/data'
import { formatDate } from '@/utils/date'
import { replaceSearchTexts } from '@/utils/filtering'
import { DEFAULT_LIMIT_SELECTED } from '@/defaults/filtering'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading()

// Kit Table -------------------------------------------------

import { useKitTable } from './composables/kitTable'
const { headers } = useKitTable()

// -----------------------------------------------------------

// Handle filters --------------------------------------------

const filters = ref<IFilters>({ searches: [], limit: DEFAULT_LIMIT_SELECTED })

function handleSearch({ searches, limit }: IFilters) {
  filters.value = { searches: replaceSearchTexts(searches, []), limit }
  initTestKits()
}

// -----------------------------------------------------------

// DataTable sort --------------------------------------------

import { STATUS_ORDERING } from '@/defaults/sorting'

const sortOrderingMap = ref({
  status: STATUS_ORDERING,
})

// -----------------------------------------------------------

// Get kits --------------------------------------------------

import { getTestKits } from '@/modules/kit'

const kits = ref<ITestKitDT[]>([])

async function initTestKits() {
  kits.value = await getTestKits(filters.value)
  setLoading(false)
}
initTestKits()

// -----------------------------------------------------------

// Buttons ---------------------------------------------------

import { partnerStore } from '@/stores/partner'
import { accountAuthStore } from '@/stores/auth'

function getQuestionnaireTooltip(data: ITestKitDT) {
  if (!partnerStore.value.C1_is_lifestyle_questionnaire_required)
    return t('instruction.notRequiredQuestionnaire')
  if (data.questionnaire_status === 'finished') return t('action.viewQuestionnaire')
  if (data.questionnaire_status === 'started') return t('action.continueQuestionnaire')
  return t('action.doQuestionnaire')
}

function getQuestionnaireButtonClass(data: ITestKitDT) {
  if (partnerStore.value.C1_is_lifestyle_questionnaire_required) {
    if (data.questionnaire_status === 'finished') return 'c-btn-emerald-light'
    if (data.questionnaire_status === 'started') return 'c-btn-amber-light'
  }
  return 'c-btn-slate-light'
}

function checkDisabledReportButton(data: ITestKitDT) {
  const hasRightToForward = accountAuthStore.permissions.includes('forward_test_report')
  if (hasRightToForward) return !data.show_report2partner_date
  // Disabled for user that's not have 'forward_test_report' permission until show_report2partner_doctor_date is available
  return !data.show_report2partner_doctor_date
}

// -----------------------------------------------------------
</script>
