<template>
  <div>
    <Container :title="t('title.mainDashboardTitle')" bordered responsiveHeader>
      <template #headerRight>
        <div class="tw-flex tw-items-center tw-gap-3">
          <div class="tw-font-medium">{{ t('title.affiliate') }}:</div>
          <InputBox
            id="main-dropdown"
            v-model="currentAffiliate"
            type="dropdown"
            :options="options"
            isI18n
            showFilter
            :showClear="false"
            class="tw-w-64"
          />
        </div>
      </template>
      <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
        {{ displayMessage.message }}
      </Message>
      <LoadingScreen v-if="isLoading" />
      <div v-else class="tw-grid tw-grid-cols-1 lg:tw-grid-cols-2 tw-gap-6">
        <div class="tw-grid tw-grid-cols-2 tw-gap-6">
          <VisualizerCard
            :title="t('title.customersNumber')"
            :subtitle="t('instruction.dashboard30DaysDiff')"
            class="tw-col-span-2 md:tw-row-span-6"
          >
            <DifferentVisualizer :data="data.customer" />
            <VerticalBarVisualizer id="customer-6m" :data="customer6MBar" class="tw-h-48 tw-mt-6" />
          </VisualizerCard>
          <VisualizerCard
            :title="t('title.consentNumber')"
            :subtitle="t('instruction.dashboard30DaysDiff')"
          >
            <DifferentVisualizer :data="data.consent" />
          </VisualizerCard>
          <VisualizerCard
            :title="t('title.kitRegisteredNumber')"
            :subtitle="t('instruction.dashboard30DaysDiff')"
          >
            <DifferentVisualizer :data="data.lab_test" />
          </VisualizerCard>
        </div>
        <VisualizerCard
          :title="t('title.kitStatuses')"
          :subtitle="selectedStatus"
          :showPrevious="!!selectedStatus"
          @previous="changeChart(undefined)"
        >
          <EmptyMessage v-if="noStatusData" class="tw-h-full" />
          <template v-else>
            <SunBurstVisualizer
              v-if="selectedStatus === 'Successful or Closed'"
              id="success-statuses"
              :data="successStatusData"
            />
            <FunnelVisualizer
              v-else
              id="order-statuses"
              :data="orderStatusData"
              :interactableLabels="interactableStatus"
              @clickLabel="changeChart"
            />
          </template>
        </VisualizerCard>
        <VisualizerCard :title="t('title.kitPackage')" class="lg:tw-col-span-2">
          <EmptyMessage v-if="noPackageData" />
          <TreeMapVisualizer v-else id="test-package" :data="packageData" />
        </VisualizerCard>
        <VisualizerCard :title="t('title.kitRegisteredNumberTimeSeries')" class="lg:tw-col-span-2">
          <LoadingScreen v-if="isTimeSeriesLoading" />
          <div v-else class="tw-grid tw-grid-cols-1 lg:tw-grid-cols-12 tw-gap-6">
            <TimeSeriesFilter
              :affiliates="labTestTimeSeries.affiliates"
              :colors="labTestTimeSeries.colorMap"
              :packageOptions="packageOptions"
              v-model:selectedAffiliates="selectedAffiliates"
              v-model:selectedPackage="selectedPackage"
              class="lg:tw-col-span-3 lg:tw-border-r lg:tw-pr-6"
            />
            <TimeSeriesVisualizer
              id="lab-test-timeseries"
              :data="labTestTimeSeries.data"
              :range="labTestTimeSeries.range"
              class="lg:tw-col-span-9 -tw-ml-6 lg:tw-ml-0"
            />
          </div>
        </VisualizerCard>
      </div>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { computed, nextTick, ref, watch } from 'vue'
import axios, { AxiosError } from 'axios'

import Message from 'primevue/message'
import Container from '@/components/Container.vue'
import InputBox from '@/components/InputBox.vue'
import LoadingScreen from '@/components/built-in/LoadingScreen.vue'
import EmptyMessage from './components/EmptyMessage.vue'
import VisualizerCard from './components/VisualizerCard.vue'
import DifferentVisualizer from './components/DifferentVisualizer.vue'
import TreeMapVisualizer from './components/TreeMapVisualizer.vue'
import FunnelVisualizer from './components/FunnelVisualizer.vue'
import SunBurstVisualizer from './components/SunBurstVisualizer.vue'
import TimeSeriesVisualizer from './components/TimeSeriesVisualizer.vue'
import TimeSeriesFilter from './components/TimeSeriesFilter.vue'
import VerticalBarVisualizer from './components/VerticalBarVisualizer.vue'

import equal from 'fast-deep-equal'
import { IChoice } from '@/types'
import { IAffiliate } from '@/types/data'
import { DEFAULT_FILTERS_ALL } from '@/defaults/filtering'
import { COLOR_SCHEME_LG, DASHBOARD_INIT_STATE } from '@/defaults/dashboard'
import {
  IBarVisualizer,
  IDashboard,
  IFunnelVisualizer,
  ISuccessStatusVisualizer,
  ISunBurstVisualizer,
  ITimeSeriesVisualizer,
  ITreeMapVisualizer,
} from '@/types/dashboard'
import { getCSRFConfig } from '@/utils/auth'
import { createChoices } from '@/utils/form'
import { scrollToBottom } from '@/utils/screen'

interface ILabTestTimeSeriesProps {
  affiliates: string[]
  colorMap: { [key: string]: string }
  data: ITimeSeriesVisualizer[]
  range: [string, string]
}

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading()
const { isLoading: isTimeSeriesLoading, setLoading: setTimeSeriesLoading } = useLoading(false)

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

// Affiliate Dropdown -------------------------------------

import { accountAuthStore } from '@/stores/auth'

import { useAffiliate } from '@/composables/affiliate'
const { getAffiliates, setAffiliateOptions, AFFILIATE_OPTIONS } = useAffiliate()

const affiliates = ref<IAffiliate[]>([])
const currentAffiliate = ref<string | number>(-1)

const options = computed(() => {
  return [{ label: 'title.affiliateAll', value: -1 }, ...AFFILIATE_OPTIONS.value]
})

async function initAffiliates() {
  affiliates.value = await getAffiliates(DEFAULT_FILTERS_ALL)
  setAffiliateOptions(affiliates.value, 'id')
  currentAffiliate.value = (route.query.affiliate as string) || accountAuthStore.affiliate?.id || -1
}
initAffiliates()

// --------------------------------------------------------

// Data ---------------------------------------------------

const data = ref<IDashboard>(JSON.parse(JSON.stringify(DASHBOARD_INIT_STATE)))

const initializerTimeout = ref<NodeJS.Timeout>()

const packageData = computed<ITreeMapVisualizer>(() => {
  const raw = data.value.test_packages
  return {
    labels: raw.affiliate_id,
    parents: raw.test_package,
    values: raw.count,
  }
})

async function initDashboardData() {
  try {
    // Set loading
    displayMessage.value.isShown = false
    setLoading(true)

    // Get data
    const specificAffiliateID = currentAffiliate.value === -1 ? undefined : currentAffiliate.value
    const params = { params: { affiliate_id: specificAffiliateID } }
    const result = await axios.get('/api/dashboard', getCSRFConfig(params))

    // Assign data to reactive object
    Object.assign(data.value, result.data)

    // Set package options
    packageOptions.value = createChoices(
      [...new Set(data.value.test_packages.test_package)].filter((pkg) => pkg[0] === 'P').sort()
    )
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    displayMessage.value.message = t('error.cannotLoadData')
    displayMessage.value.isShown = true
  } finally {
    setLoading(false)
  }
}

async function initKitTimeSeriesData() {
  try {
    // Set loading
    displayMessage.value.isShown = false
    setTimeSeriesLoading(true)

    // Get data
    const specificAffiliateID = currentAffiliate.value === -1 ? undefined : currentAffiliate.value
    const params = {
      params: { affiliate_id: specificAffiliateID, package: selectedPackage.value },
    }
    const result = await axios.get('/api/dashboard/time-series/kits', getCSRFConfig(params))

    // Assign data to reactive object
    Object.assign(data.value.time_series, result.data)
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    }
    displayMessage.value.isShown = true
  } finally {
    setTimeSeriesLoading(false)
    // Scroll to bottom
    await nextTick()
    scrollToBottom(true)
  }
}

watch(
  () => currentAffiliate.value,
  () => {
    // Prevent multiple requests on change current affiliate
    clearTimeout(initializerTimeout.value)
    router.replace({
      query: { affiliate: currentAffiliate.value === -1 ? undefined : currentAffiliate.value },
    })
    initializerTimeout.value = setTimeout(() => initDashboardData(), 1000)
  },
  { immediate: true }
)

// --------------------------------------------------------

// Check No Data ------------------------------------------

const noPackageData = computed(() =>
  equal(DASHBOARD_INIT_STATE.test_packages, data.value.test_packages)
)

const noStatusData = computed(() => {
  const noOrder = data.value.order_status.count.every((count) => count === 0)
  const noSuccess = equal(DASHBOARD_INIT_STATE.success_status, data.value.success_status)
  return noOrder || noSuccess
})

// --------------------------------------------------------

// Customer Bar -------------------------------------------

const customer6MBar = computed<IBarVisualizer>(() => {
  const raw = data.value.customer.previous_6_months
  if (!raw) return { x: [], y: [] }
  return {
    x: raw.month_year,
    y: raw.count,
  }
})

// --------------------------------------------------------

// Time Series --------------------------------------------

const selectedAffiliates = ref<string[]>([])
const selectedPackage = ref<string>()

const packageOptions = ref<IChoice[]>([])

function isSelectedAffiliate(affiliate: string) {
  return selectedAffiliates.value.length === 0 || selectedAffiliates.value.includes(affiliate)
}

const labTestTimeSeries = computed<ILabTestTimeSeriesProps>(() => {
  // Create array of unique affiliates (after passed selected affiliates filter)
  const raw = data.value.time_series.data
  const uniqueAffiliates = [...new Set(raw.affiliate_name)]
  // Create color map for each affiliate
  const colorMap = Object.fromEntries(
    uniqueAffiliates.map((affiliate, index) => [
      affiliate,
      COLOR_SCHEME_LG[index % COLOR_SCHEME_LG.length],
    ])
  )
  // Create data object for each affiliate
  const dataByAffiliate = Object.fromEntries(
    uniqueAffiliates
      .filter((affiliate) => isSelectedAffiliate(affiliate))
      .map((affiliate) => [
        affiliate,
        {
          name: affiliate,
          x: [],
          y: [],
          line: { color: colorMap[affiliate] },
        } as ITimeSeriesVisualizer,
      ])
  )
  // Assign data to each affiliate (after passed selected affiliates filter)
  raw.affiliate_name.forEach((affiliate, index) => {
    if (!isSelectedAffiliate(affiliate)) return
    dataByAffiliate[affiliate].x.push(raw.register_date[index])
    dataByAffiliate[affiliate].y.push(raw.count[index])
  })
  // Sort affiliate by highest count
  const sortedData = Object.values(dataByAffiliate)
  sortedData.sort((a, b) => {
    const aSum = Math.max(...a.y)
    const bSum = Math.max(...b.y)
    return bSum - aSum
  })
  // Get date min-max range
  const dates = [...raw.register_date]
  dates.sort()
  return {
    affiliates: uniqueAffiliates,
    colorMap: colorMap,
    data: sortedData,
    range: [dates[0], dates[dates.length - 1]],
  }
})

// Get time series data on change selected package
watch(
  () => selectedPackage.value,
  () => initKitTimeSeriesData()
)

// Prevent scroll position reset on change selected affiliates or package
watch(
  () => [selectedAffiliates.value, selectedPackage.value],
  async () => {
    await nextTick()
    scrollToBottom(true)
  }
)

// --------------------------------------------------------

// Order Statuses ------------------------------------------

const orderStatusData = computed<IFunnelVisualizer>(() => {
  const raw = data.value.order_status
  return {
    x: raw.count,
    y: raw.status.short,
    tooltips: raw.status.full,
  }
})

const interactableStatus = ['Successful or Closed']
const selectedStatus = ref<string>()

function changeChart(label: string | undefined) {
  selectedStatus.value = label
}

// --------------------------------------------------------

// Success/Close Statuses ---------------------------------

function countGroupMembers(raw: ISuccessStatusVisualizer) {
  let successCount = 0
  let closeCount = 0
  raw.task_group.forEach((group, index) => {
    if (group === 'Successful') successCount += raw.count[index]
    else if (group === 'Closed') closeCount += raw.count[index]
  })
  return { successCount, closeCount }
}

const successStatusData = computed<ISunBurstVisualizer>(() => {
  const raw = data.value.success_status
  const { successCount, closeCount } = countGroupMembers(raw)
  return {
    labels: ['Successful', 'Closed', ...raw.status],
    parents: ['', '', ...raw.task_group],
    values: [successCount, closeCount, ...raw.count],
  }
})

// --------------------------------------------------------
</script>
