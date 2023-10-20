<template>
  <div>
    <Container title="Dashboard">
      <template #headerRight>
        <InputBox
          id="main-dropdown"
          v-model="currentAffiliate"
          :options="options"
          type="dropdown"
          class="tw-w-64"
        />
      </template>
      <div class="tw-grid tw-grid-cols-4 tw-grid-rows-3 tw-gap-6">
        <VisualizerCard :title="t('title.customers')" :subtitle="t('instruction.dashboard30DaysDiff')" class="tw-row-span-2">
          <DifferentVisualizer :data="data.customer" />
        </VisualizerCard>
        <VisualizerCard :title="t('title.consentsActive')" :subtitle="t('instruction.dashboard30DaysDiff')">
          <DifferentVisualizer :data="data.consent" />
        </VisualizerCard>
        <VisualizerCard :title="t('title.orderStatuses')" class="tw-col-span-2 tw-row-span-3" />
        <VisualizerCard :title="t('title.kitsRegisteredAmount')" :subtitle="t('instruction.dashboard30DaysDiff')">
          <DifferentVisualizer :data="data.lab_test" />
        </VisualizerCard>
        <VisualizerCard :title="t('title.kitPackage')" class="tw-col-span-2" />
      </div>
    </Container>
    <div id="tester" class="tw-w-full tw-h-96"></div>
  </div>
</template>
<script lang="ts" setup>
import { computed, onMounted, ref } from 'vue'
import Plotly from 'plotly.js-dist-min'

import Container from '@/components/Container.vue'
import VisualizerCard from './components/VisualizerCard.vue'

import { IAffiliate } from '@/types/data'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Affiliate Dropdown -------------------------------------

import { getAffiliates, setAffiliateOptions, AFFILIATE_OPTIONS } from '@/modules/affiliate'
import InputBox from '@/components/InputBox.vue'

const affiliates = ref<IAffiliate[]>([])
const currentAffiliate = ref(-1)

const options = computed(() => {
  return [{ label: t('title.affiliateAll'), value: -1 }, ...AFFILIATE_OPTIONS.value]
})

async function initAffiliates() {
  affiliates.value = await getAffiliates()
  setAffiliateOptions(affiliates.value, 'id')
}
initAffiliates()

// --------------------------------------------------------

// Data ---------------------------------------------------

import dashboardMock from '@/mocks/dashboard.json'
import { IDashboard } from '@/types/dashboard'
import DifferentVisualizer from './components/DifferentVisualizer.vue'

const data = ref<IDashboard>(dashboardMock)

// --------------------------------------------------------

onMounted(() => {
  const tester = document.getElementById('tester')
  if (!tester) return
  Plotly.newPlot(
    tester,
    [
      {
        x: [1, 2, 3, 4, 5],
        y: [1, 2, 4, 8, 16],
      },
    ],
    {
      margin: { t: 0 },
    }
  )
})
</script>
