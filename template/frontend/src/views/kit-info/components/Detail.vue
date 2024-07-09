<template>
  <div>
    <Container notitle>
      <div
        class="tw-flex sm:tw-justify-between sm:tw-flex-row tw-flex-col sm:tw-items-center sm:tw-pb-0 tw-pb-6"
      >
        <div
          class="tw-flex-grow tw-grid tw-grid-cols-1 tw-text-base sm:tw-pt-0 tw-pt-8 sm:tw-order-first tw-order-last"
        >
          <div class="tw-flex tw-justify-between">
            <span
              class="tw-text-xl tw-flex tw-items-center tw-justify-left tw-bg-white tw-font-medium"
            >
              <InlineDisplay :title="t('title.customerName') + ':'" :emptyMessage="!displayName">
                {{ displayName }}
              </InlineDisplay>
            </span>
          </div>
        </div>
      </div>
    </Container>
    <Timeline
      :events="timeline.processes"
      :passedEvents="timeline.passedEvents"
      :currentIndex="timeline.currentIndex"
      :lineLabels="timeline.lineLabels"
      class="tw-my-16 lg:tw-mx-16 tw-mx-10"
      v-if="isPartnerRole"
    />
    <OrderDetail
      :key="order.lab_number"
      :data="order"
      :disabledQuestionnaire="disabledQuestionnaire"
    >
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
    <CustomerDetail
        v-if="customer.parent_id && customer.parent_profile"
        profileType="parent"
        :key="customer.parent_id"
        :data="customer.parent_profile"
      />
    <CustomerDetail :key="(customer.id as number)" :data="customer">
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
    <HealthDetail :key="(customer.id as number)" :data="customer" />
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed, ref } from 'vue'

import Button from '@/components/Button.vue'
import Timeline from '@/components/Timeline.vue'
import CustomerDetail from '@/views/customer-info/components/CustomerDetail.vue'
import HealthDetail from '@/views/customer-info/components/HealthDetail.vue'
import OrderDetail from './OrderDetail.vue'
import KitDetail from './KitDetail.vue'
import AffiliateDetail from './AffiliateDetail.vue'
import InlineDisplay from '@/components/InlineDisplay.vue'
import Container from '@/components/Container.vue'

import { ITestKitInfo, ITestOrderInfo, ICustomerProfile, ITestKitAffiliateInfo } from '@/types/data'
import { tabConfig } from '../configs/kitConfig'

defineOptions({ inheritAttrs: false })

const props = defineProps({
  order: { type: Object as PropType<ITestOrderInfo>, required: true },
  kit: { type: Object as PropType<ITestKitInfo>, required: true },
  kitAffiliate: { type: Object as PropType<ITestKitAffiliateInfo>, required: true },
  customer: { type: Object as PropType<ICustomerProfile>, required: true },
  disabledQuestionnaire: { type: Boolean },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

import { useName } from '@/composables/name'
const { getFullname } = useName()

const displayName = computed(() => getFullname(props.customer))

// Timeline -------------------------------------------

import { orderProcesses } from '../configs/orderConfig'
import { formatDate, getDateDiff } from '@/utils/date'

const timeline = computed(() => {
  const processes = JSON.parse(JSON.stringify(orderProcesses.value)) as typeof orderProcesses.value
  // Set subtitle for each process
  processes[3].subtitle = formatDate(props.order.show_report2partner_doctor_date) || ''
  processes[2].subtitle = formatDate(props.order.show_report2partner_date) || ''
  processes[1].subtitle = formatDate(props.order.received_date) || ''
  processes[0].subtitle = formatDate(props.kit.register_date) || ''
  // Set current index
  let currentIndex
  if (props.order.show_report2partner_doctor_date) currentIndex = 3
  else if (props.order.show_report2partner_date) currentIndex = 2
  else if (props.order.received_date) currentIndex = 1
  else if (props.kit.register_date) currentIndex = 0
  // Set passed events
  const passedEvents = currentIndex ? [...Array(currentIndex + 1).keys()] : []
  const lineLabels: string[] = []
  const dates = [
    props.kit.register_date,
    props.order.received_date,
    props.order.show_report2partner_date,
    props.order.show_report2partner_doctor_date,
  ]
  processes.forEach((process, index) => {
    // Set title for each process
    process.title = t(orderProcesses.value[index].title)
    // Set line labels
    if (!index) return
    const diff = getDateDiff(dates[index - 1], dates[index])
    if (isNaN(diff)) lineLabels.push('')
    else lineLabels.push(`${diff} ${t('common.day')}`)
  })
  return { processes, passedEvents, currentIndex, lineLabels }
})

// ----------------------------------------------------

// Check Account Role ---------------------------------

import { accountAuthStore } from '@/stores/auth'
import { PARTNER_ROLES } from '@/defaults/account'
const isPartnerRole = ref(false)
const accountRoles = ref(accountAuthStore.roles)

// Check if any account system_role role is included in partner role
isPartnerRole.value = accountRoles.value.some((role) => PARTNER_ROLES.includes(role.system_role))

// ----------------------------------------------------
</script>
