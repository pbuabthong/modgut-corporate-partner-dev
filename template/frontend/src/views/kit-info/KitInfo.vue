<template>
  <div class="tw-relative">
    <Container v-if="currentSection !== 'detail'" notitle>
      <Tab :tabs="tabs" :active="(route.query.section as string)" @changeTab="changeTab" />
    </Container>
    <Component
      :is="currentComponent"
      :order="order"
      :kit="kit"
      :customer="customer"
      :hashCode="route.params.code"
      :kitAffiliate="kitAffiliate"
      :disabledQuestionnaire="disabledQuestionnaire"
      class="tw-mb-6"
    />
  </div>
</template>
<script setup lang="ts">
import { ref, computed } from 'vue'

import Container from '@/components/Container.vue'
import Tab from '@/components/Tab.vue'
import Detail from './components/Detail.vue'
import Questionnaire from './components/Questionnaire.vue'
import ConsentInfo from '../customer-info/components/ConsentInfo.vue'
import Report from './components/Report.vue'

import { useRoute, useRouter } from 'vue-router'
const route = useRoute()
const router = useRouter()

// Tabs ---------------------------------------------

const tabComponents = {
  detail: Detail,
  questionnaire: Questionnaire,
  report: Report,
  consent: ConsentInfo,
}

import { tabConfig } from './configs/kitConfig'
const tabs = ref(tabConfig)

const currentSection = computed(() => route.query.section as keyof typeof tabs.value)
const currentComponent = computed(() => tabComponents[currentSection.value])

function changeTab(key: string) {
  router.replace({ query: { section: key } })
}

if (!route.query.section) changeTab('detail')

// --------------------------------------------------

// Kit Info -----------------------------------------

import { AxiosError } from 'axios'

import {
  getTestKit,
  formatTestKitInfo,
  formatTestOrder,
  formatTestKitAffiliateInfo,
} from '@/modules/kit'
import { ICustomerProfile, ITestKitInfo, ITestOrderInfo, ITestKitAffiliateInfo } from '@/types/data'
import {
  CUSTOMER_PROFILE_FORM_INIT_STATE,
  TEST_KIT_INFO_INIT_STATE,
  TEST_ORDER_INFO_INIT_STATE,
  TEST_KIT_AFFILIATE_INFO_INIT_STATE,
} from '@/assets/default'

const order = ref<ITestOrderInfo>({ ...TEST_ORDER_INFO_INIT_STATE })
const kit = ref<ITestKitInfo>({ ...TEST_KIT_INFO_INIT_STATE })
const kitAffiliate = ref<ITestKitAffiliateInfo>({ ...TEST_KIT_AFFILIATE_INFO_INIT_STATE })
const customer = ref<ICustomerProfile>({ ...CUSTOMER_PROFILE_FORM_INIT_STATE })
const disabledQuestionnaire = ref<boolean>(true)

async function initKitDetail() {
  try {
    const result = await getTestKit(route.params.code as string)
    Object.assign(order.value, formatTestOrder(result.test_order, result.lab_test))
    Object.assign(kit.value, formatTestKitInfo(result.lab_test))
    Object.assign(kitAffiliate.value, formatTestKitAffiliateInfo(result.lab_test, result.customer))
    Object.assign(customer.value, result.customer)
    disabledQuestionnaire.value = result.disabled_questionnaire
  } catch (error) {
    console.error(error)
    if (error instanceof AxiosError) {
      if (error.response?.status === 404) router.replace({ name: '404' })
    }
  }
}
initKitDetail()

// --------------------------------------------------
</script>
