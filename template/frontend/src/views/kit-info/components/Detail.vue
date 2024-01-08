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
    <AffiliateDetail :key="kitAffiliate.hn" :data="kitAffiliate" />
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
          :label="t('title.allKits')"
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
import { PropType, computed } from 'vue'

import Button from '@/components/Button.vue'
import Timeline from '@/components/Timeline.vue'
import CustomerDetail from '@/views/customer-info/components/CustomerDetail.vue'
import HealthDetail from '@/views/customer-info/components/HealthDetail.vue'
import OrderDetail from './OrderDetail.vue'
import KitDetail from './KitDetail.vue'
import AffiliateDetail from './AffiliateDetail.vue'

import { ITestKitInfo, ITestOrderInfo, ICustomerProfile, ITestKitAffiliateInfo } from '@/types/data'

const props = defineProps({
  order: { type: Object as PropType<ITestOrderInfo>, required: true },
  kit: { type: Object as PropType<ITestKitInfo>, required: true },
  kitAffiliate: { type: Object as PropType<ITestKitAffiliateInfo>, required: true },
  customer: { type: Object as PropType<ICustomerProfile>, required: true },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

import { tabConfig } from '../configs/kitConfig'

// Timeline -------------------------------------------

import { orderProcesses } from '../configs/orderConfig'
import { formatDate } from '@/utils/date'

const timeline = computed(() => {
  let currentIndex
  orderProcesses.value[2].subtitle = formatDate(props.order.show_report2partner_date) || ''
  orderProcesses.value[1].subtitle = formatDate(props.order.received_date) || ''
  orderProcesses.value[0].subtitle = formatDate(props.kit.register_date) || ''
  if (props.order.show_report2partner_date) currentIndex = 2
  else if (props.order.received_date) currentIndex = 1
  else if (props.kit.register_date) currentIndex = 0
  return { processes: orderProcesses.value, currentIndex }
})

// ----------------------------------------------------
</script>
