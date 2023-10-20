<template>
  <div>
    <Timeline :events="timeline.processes" :currentIndex="timeline.currentIndex" />
    <OrderDetail :key="order.lab_number" :data="order">
      <template #headerRight>
        <div class="tw-flex tw-items-center tw-gap-3">
          <Button
            @click="router.push({ query: { section: 'questionnaire' } })"
            :label="t(tabConfig.questionnaire.label)"
            :icon="tabConfig.questionnaire.icon"
            buttonType="rightSlash"
            rounded
            class="c-btn-pri"
          />
          <Button
            @click="router.push({ query: { section: 'report' } })"
            :label="t(tabConfig.report.label)"
            :icon="tabConfig.report.icon"
            buttonType="rightSlash"
            rounded
            class="c-btn-pri"
          />
        </div>
      </template>
    </OrderDetail>
    <KitDetail :key="kit.hash_code" :data="kit">
      <template #headerRight>
        <Button
          @click="router.push({ query: { section: 'consent' } })"
          :label="t(tabConfig.consent.label)"
          :icon="tabConfig.consent.icon"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </template>
    </KitDetail>
    <CustomerDetail :key="customer.id" :data="customer">
      <template #headerRight>
        <Button
          @click="
            router.push({
              name: 'customerInfo',
              params: { id: customer.id },
              query: { section: 'kits' },
            })
          "
          :label="t('title.kits')"
          icon="fa-solid fa-vial"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </template>
    </CustomerDetail>
    <HealthDetail :key="customer.id" :data="customer" />
  </div>
</template>
<script lang="ts" setup>
import { computed, ref } from 'vue'

import Button from '@/components/Button.vue'

import Timeline from '@/components/Timeline.vue'
import CustomerDetail from '@/views/customer-info/components/CustomerDetail.vue'
import HealthDetail from '@/views/customer-info/components/HealthDetail.vue'
import OrderDetail from './OrderDetail.vue'
import KitDetail from './KitDetail.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRoute, useRouter } from 'vue-router'
const route = useRoute()
const router = useRouter()

import { tabConfig } from '../configs/kitConfig'

// Kit Detail -----------------------------------------

import { getTestKit, formatTestKitInfo, formatTestOrder } from '@/modules/kit'
import { ICustomerProfile, ITestKitInfo, ITestOrderInfo } from '@/types/data'
import {
  CUSTOMER_PROFILE_FORM_INITIATE_STATE,
  TEST_KIT_INFO_INITIATE_STATE,
  TEST_ORDER_INFO_INITIATE_STATE,
} from '@/assets/default'

const order = ref<ITestOrderInfo>({ ...TEST_ORDER_INFO_INITIATE_STATE })
const kit = ref<ITestKitInfo>({ ...TEST_KIT_INFO_INITIATE_STATE })
const customer = ref<ICustomerProfile>({ ...CUSTOMER_PROFILE_FORM_INITIATE_STATE })

async function initKitDetail() {
  const result = await getTestKit(route.params.code as string)
  Object.assign(order.value, formatTestOrder(result.test_order, result.lab_test))
  Object.assign(kit.value, formatTestKitInfo(result.lab_test))
  Object.assign(customer.value, result.customer)
}
initKitDetail()

// ----------------------------------------------------

// Timeline -------------------------------------------

import { orderProcesses } from '../configs/orderConfig'

const timeline = computed(() => {
  let currentIndex
  if (order.value.show_report2research_date) {
    orderProcesses.value[2].subtitle = order.value.show_report2research_date
    currentIndex = 2
  } else if (order.value.received_date) {
    orderProcesses.value[1].subtitle = order.value.received_date
    currentIndex = 1
  } else if (kit.value.register_date) {
    orderProcesses.value[0].subtitle = kit.value.register_date
    currentIndex = 0
  }
  return { processes: orderProcesses.value, currentIndex }
})

// ----------------------------------------------------
</script>
