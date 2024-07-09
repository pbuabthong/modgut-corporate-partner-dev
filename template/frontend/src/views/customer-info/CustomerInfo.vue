<template>
  <div>
    <Container notitle>
      <div
        class="tw-flex tw-flex-col lg:tw-flex-row tw-items-center lg:tw-justify-between tw-gap-6"
      >
        <div class="tw-flex-1 tw-text-base lg:tw-order-first tw-order-last">
          <InlineDisplay
            :title="`${t('title.customerName')}:`"
            :emptyMessage="!identifier.fullname"
            class="tw-text-xl tw-font-medium"
          >
            {{ identifier.fullname }}
          </InlineDisplay>
        </div>
        <div class="tw-flex-initial lg:tw-border-l lg:tw-pl-6">
          <SelectButton
            v-model="section"
            :options="sectionOptions"
            :selectOption="section == 'consent' ? 'info' : undefined"
          />
        </div>
      </div>
    </Container>
    <Message :displayMessage="displayMessage" />
    <template v-if="section === 'info'">
      <CustomerDetail
        v-if="customer.parent_id && customer.parent_profile"
        profileType="parent"
        :key="customer.parent_id"
        :data="customer.parent_profile"
      />
      <CustomerAffiliate :profileType="customer.parent_id ? 'minor' : 'adult'" />
      <CustomerDetail
        :key="(customer.id as number)"
        :data="customer"
        :isDifferentAffiliate="isDifferentAffiliate"
      />
      <HealthDetail :key="(customer.id as number)" :data="customer" />
    </template>
    <template v-else-if="section === 'kits'">
      <RegisteredKits />
    </template>
    <template v-else-if="section === 'consent'">
      <ConsentInfo :isDifferentAffiliate="isDifferentAffiliate" />
    </template>
  </div>
</template>
<script lang="ts" setup>
import { ref, watch } from 'vue'

import Message from '@/components/Message.vue'
import ConsentInfo from './components/ConsentInfo.vue'
import RegisteredKits from './components/RegisteredKits.vue'
import Container from '@/components/Container.vue'
import CustomerDetail from './components/CustomerDetail.vue'
import CustomerAffiliate from '../customer-affiliates/CustomerAffiliate.vue'
import HealthDetail from './components/HealthDetail.vue'
import InlineDisplay from '@/components/InlineDisplay.vue'
import SelectButton from '@/components/SelectButton.vue'

import { ICustomerIdentifier, ICustomerProfile, IRelatedAffiliate } from '@/types/data'
import { CUSTOMER_IDENTIFIER_INIT_STATE, CUSTOMER_PROFILE_FORM_INIT_STATE } from '@/defaults'
import { hasID } from '@/utils/form'

import { onBeforeRouteLeave, useRoute } from 'vue-router'
const route = useRoute()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useName } from '@/composables/name'
const { getFullname } = useName()

// Customer Info --------------------------------------------------

import { accountAuthStore } from '@/stores/auth'

import { refreshCustomerStore, clearCustomerStore } from '@/stores/customer'

const customer = ref<ICustomerProfile>({ ...CUSTOMER_PROFILE_FORM_INIT_STATE })
const identifier = ref<ICustomerIdentifier>({ ...CUSTOMER_IDENTIFIER_INIT_STATE })
const isDifferentAffiliate = ref(true)

async function initCustomerInfo() {
  try {
    // Get customer info if ID is provided
    const cid = parseInt(route.params.id as string)
    if (!hasID(cid)) return
    customer.value = await refreshCustomerStore(parseInt(route.params.id as string))

    // Set identifier
    identifier.value = {
      hn: customer.value.hn,
      fullname: getFullname(customer.value),
      dob: customer.value.dob,
    }

    // Set is differentAffiliate
    if (customer.value.affiliates) {
      isDifferentAffiliate.value = !customer.value.affiliates.some(
        (item: IRelatedAffiliate) => item.affiliate.id === accountAuthStore.affiliate?.id
      )
    } else {
      isDifferentAffiliate.value = true // or handle the undefined case as needed
    }
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    } else {
      displayMessage.value.message = t('error.unknown')
    }
    displayMessage.value.isShown = true
  }
}

onBeforeRouteLeave(() => clearCustomerStore())

watch(
  () => route.params.id,
  () => initCustomerInfo()
)

initCustomerInfo()

// ------------------------------------------------------------------

import { AxiosError } from 'axios'

import { useSection } from '@/composables/section'
const { section } = useSection('info')

// Section selector
const sectionOptions = [
  { title: 'title.customerInfo', value: 'info' },
  { title: 'title.kitsRegisteredShort', value: 'kits' },
]
</script>
