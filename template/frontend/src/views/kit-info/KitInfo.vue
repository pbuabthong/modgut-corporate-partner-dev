<template>
  <div class="tw-relative">
    <Container notitle v-if="currentSection !== 'detail'">
      <div
        class="tw-flex tw-flex-col lg:tw-flex-row tw-items-center lg:tw-justify-between tw-gap-6"
      >
        <div class="tw-flex tw-flex-col tw-gap-3">
          <div class="tw-grid tw-grid-cols-2 xl:tw-gap-x-24 tw-gap-5 tw-gap-y-3">
            <div v-for="(value, key) in cardInfo">
              <InlineDisplay
                :title="t(cardConfig[key].label)"
                :emptyMessage="!cardInfo"
                class="xl:tw-text-base tw-text-sm tw-font-medium"
                v-if="key != 'affiliate'"
                >
                <div class="tw-text-truncate">{{ value }}</div>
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
        <div class="tw-flex-initial lg:tw-border-l lg:tw-pl-3">
          <Button
              @click="
                router.push({
                  name: 'customerInfo',
                  params: { id: customer.id },
                  query: { section: 'info' },
                })
              "
              :label="t('title.customerInfo')"
              icon="fa-solid fa-circle-info"
              buttonType="rightSlash"
              rounded
              class="c-btn-pri"
              :showTextOnSM="true"
            />
        </div>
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
import Tab from '@/components/Tab.vue'
import Detail from './components/Detail.vue'
import Questionnaire from './components/Questionnaire.vue'
import ConsentInfo from '../customer-info/components/ConsentInfo.vue'
import Report from './components/Report.vue'
import Button from '@/components/Button.vue'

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
  const result = await getTestKit(route.params.code as string)
  setCardInfo(result.lab_test, result.customer)
  Object.assign(order.value, formatTestOrder(result.test_order, result.lab_test))
  Object.assign(kit.value, formatTestKitInfo(result.lab_test))
  Object.assign(kitAffiliate.value, formatTestKitAffiliateInfo(result.lab_test, result.customer))
  Object.assign(customer.value, result.customer)
  disabledQuestionnaire.value = result.disabled_questionnaire
}
initKitDetail()

// --------------------------------------------------

// Card Info ----------------------------------------
import { getFullname, getTitleI18N } from '@/utils/profile'
import { ITestKitCard } from '@/types/data'
import { TEST_KIT_CARD_INIT_STATE } from '@/assets/default'
import InlineDisplay from '@/components/InlineDisplay.vue'
import { cardConfig } from './configs/kitCardConfig'

const cardInfo = ref<ITestKitCard>({ ...TEST_KIT_CARD_INIT_STATE })

function setCardInfo(lab_test: any, customer: ICustomerProfile) {
  cardInfo.value = {
    hn: customer.hn,
    customer: t(`${getTitleI18N(customer)}`) + ' ' + getFullname(customer),
    lab_number: lab_test.lab_number,
    doctor_partner: getFullname(lab_test.doctor_partner),
    affiliate: { th: lab_test.affiliate.name_th, en: lab_test.affiliate.name_en },
  }
}
// --------------------------------------------------
</script>
