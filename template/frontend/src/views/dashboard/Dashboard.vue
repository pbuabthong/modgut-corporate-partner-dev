<template>
  <div>
    <Container title="Dashboard">
      <template #headerRight>
        <InputBox
          id="main-dropdown"
          v-model="currentAffiliate"
          type="dropdown"
          :options="options"
          showFilter
          class="tw-w-64"
        />
      </template>
      <div class="tw-grid tw-grid-cols-2 tw-gap-6">
        <div class="tw-grid tw-grid-cols-2 tw-gap-6">
          <VisualizerCard
            :title="t('title.customersAmount')"
            :subtitle="t('instruction.dashboard30DaysDiff')"
            size="lg"
            class="tw-row-span-2"
          >
            <DifferentVisualizer :data="data.customer" size="lg" />
            <div></div>
          </VisualizerCard>
          <VisualizerCard
            :title="t('title.consentedAmount')"
            :subtitle="t('instruction.dashboard30DaysDiff')"
          >
            <DifferentVisualizer :data="data.consent" />
          </VisualizerCard>
          <VisualizerCard
            :title="t('title.kitsRegistered')"
            :subtitle="t('instruction.dashboard30DaysDiff')"
          >
            <DifferentVisualizer :data="data.lab_test" />
          </VisualizerCard>
        </div>
        <VisualizerCard :title="t('title.orderStatuses')" class="tw-row-span-2">
          <FunnelVisualizer
            id="order-statuses"
            :data="orderStatusData"
            :interactableLabels="interactableStatus"
            @clickLabel=""
          />
        </VisualizerCard>
        <VisualizerCard :title="t('title.kitPackage')">
          <TreeMapVisualizer id="test-package" :data="packageData" />
        </VisualizerCard>
      </div>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { computed, ref, watch } from 'vue'

import Container from '@/components/Container.vue'
import VisualizerCard from './components/VisualizerCard.vue'
import DifferentVisualizer from './components/DifferentVisualizer.vue'
import TreeMapVisualizer from './components/TreeMapVisualizer.vue'
import FunnelVisualizer from './components/FunnelVisualizer.vue'

import { IAffiliate } from '@/types/data'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

// Affiliate Dropdown -------------------------------------

import { getAffiliates, setAffiliateOptions, AFFILIATE_OPTIONS } from '@/modules/affiliate'
import InputBox from '@/components/InputBox.vue'

const affiliates = ref<IAffiliate[]>([])
const currentAffiliate = ref(-1)

const options = computed(() => {
  return [{ label: t('title.affiliateAll'), value: -1 }, ...AFFILIATE_OPTIONS.value]
})

watch(currentAffiliate, (id: number) => {
  router.replace({ query: { affiliate: id === -1 ? undefined : id } })
})

async function initAffiliates() {
  affiliates.value = await getAffiliates()
  setAffiliateOptions(affiliates.value, 'id')
}
initAffiliates()

// --------------------------------------------------------

// Data ---------------------------------------------------

import dashboardMock from '@/mocks/dashboard.json'
import { IDashboard, IFunnelVisualizer, ITreeMapVisualizer } from '@/types/dashboard'

const data = ref<IDashboard>(dashboardMock)

const packageData = computed<ITreeMapVisualizer>(() => {
  const raw = data.value.test_package
  return {
    labels: raw.affiliate,
    parents: raw.test_package,
    values: raw.count_tube,
  }
})

// --------------------------------------------------------

// Order Statuses ------------------------------------------

const orderStatusData = computed<IFunnelVisualizer>(() => {
  const raw = data.value.order_status
  return {
    x: raw.count_status,
    y: raw.status.short,
    tooltips: raw.status.full,
  }
})

const interactableStatus = ['Successful or Closed']

// --------------------------------------------------------
</script>
