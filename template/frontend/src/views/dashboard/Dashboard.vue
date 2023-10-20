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
        <VisualizerCard
          :title="t('title.customersAmount')"
          :subtitle="t('instruction.dashboard30DaysDiff')"
          class="tw-row-span-2"
        >
          <DifferentVisualizer :data="data.customer" />
        </VisualizerCard>
        <VisualizerCard
          :title="t('title.consentedAmount')"
          :subtitle="t('instruction.dashboard30DaysDiff')"
        >
          <DifferentVisualizer :data="data.consent" />
        </VisualizerCard>
        <VisualizerCard :title="t('title.orderStatuses')" class="tw-col-span-2 tw-row-span-3" />
        <VisualizerCard
          :title="t('title.kitsRegistered')"
          :subtitle="t('instruction.dashboard30DaysDiff')"
        >
          <DifferentVisualizer :data="data.lab_test" />
        </VisualizerCard>
        <VisualizerCard :title="t('title.kitPackage')" class="tw-col-span-2">
          <TreeMapVisualizer id="test-package" :data="data.test_package" />
        </VisualizerCard>
      </div>
    </Container>
    <div id="tester" class="tw-w-full tw-h-96"></div>
  </div>
</template>
<script lang="ts" setup>
import { computed, ref, watch } from 'vue'

import Container from '@/components/Container.vue'
import VisualizerCard from './components/VisualizerCard.vue'
import DifferentVisualizer from './components/DifferentVisualizer.vue'
import TreeMapVisualizer from './components/TreeMapVisualizer.vue'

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
import { IDashboard } from '@/types/dashboard'

const data = ref<IDashboard>(dashboardMock)

// --------------------------------------------------------
</script>
