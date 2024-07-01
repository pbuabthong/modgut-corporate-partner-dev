<template>
  <div class="tw-relative">
    <Container notitle v-if="currentSection !== 'detail'">
      <div class="tw-flex tw-flex-col">
        <div class="tw-grid tw-grid-cols-2 xl:tw-gap-x-24">
          <div v-for="(value, key) in cardInfo">
            <InlineDisplay
              :title="t(cardConfig[key].label)"
              :emptyMessage="!cardInfo"
              class="xl:tw-text-base tw-text-sm tw-font-medium tw-mb-3"
              v-if="key != 'affiliate'"
            >
              <div class="tw-text-truncate">{{ value || '—' }}</div>
            </InlineDisplay>
          </div>
        </div>
        <InlineDisplay
          :title="t(cardConfig.affiliate.label)"
          :emptyMessage="!cardInfo"
          class="xl:tw-text-base tw-text-sm tw-font-medium"
        >
          {{ t('template', { ...(cardInfo.affiliate as object) }) }}
        </InlineDisplay>
      </div>
    </Container>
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
import InlineDisplay from '@/components/InlineDisplay.vue'
import Tab from '@/components/Tab.vue'
import Detail from './components/Detail.vue'
import Questionnaire from './components/Questionnaire.vue'
import ConsentInfo from '../customer-info/components/ConsentInfo.vue'
import Report from './components/Report.vue'

import { useRoute, useRouter } from 'vue-router'
const route = useRoute()
const router = useRouter()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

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

import { ICustomerProfile, ITestKitInfo, ITestOrderInfo, ITestKitAffiliateInfo } from '@/types/data'
import {
  CUSTOMER_PROFILE_FORM_INIT_STATE,
  TEST_KIT_INFO_INIT_STATE,
  TEST_ORDER_INFO_INIT_STATE,
  TEST_KIT_AFFILIATE_INFO_INIT_STATE,
} from '@/defaults'

import { useKit } from '@/composables/kit'
const { getTestKit, formatTestKitInfo, formatTestOrder, formatTestKitAffiliateInfo } = useKit()

const order = ref<ITestOrderInfo>({ ...TEST_ORDER_INFO_INIT_STATE })
const kit = ref<ITestKitInfo>(JSON.parse(JSON.stringify(TEST_KIT_INFO_INIT_STATE)))
const kitAffiliate = ref<ITestKitAffiliateInfo>({ ...TEST_KIT_AFFILIATE_INFO_INIT_STATE })
const customer = ref<ICustomerProfile>({ ...CUSTOMER_PROFILE_FORM_INIT_STATE })
const disabledQuestionnaire = ref<boolean>(true)

async function initKitDetail() {
  try {
    const result = await getTestKit(route.params.code as string)
    setCardInfo(result.lab_test, result.customer)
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

// Card Info ----------------------------------------

import { ITestKitCard } from '@/types/data'
import { TEST_KIT_CARD_INIT_STATE } from '@/defaults'
import { cardConfig } from './configs/kitCardConfig'

import { useName } from '@/composables/name'
const { getFullname } = useName()

const cardInfo = ref<ITestKitCard>({ ...TEST_KIT_CARD_INIT_STATE })

function setCardInfo(lab_test: any, customer: ICustomerProfile) {
  cardInfo.value = {
    hn: customer.hn,
    customer: getFullname(customer),
    lab_number: lab_test.lab_number,
    doctor_partner: getFullname(lab_test.doctor_partner),
    affiliate: { th: lab_test.affiliate.name_th, en: lab_test.affiliate.name_en },
  }
}
// --------------------------------------------------
</script>
