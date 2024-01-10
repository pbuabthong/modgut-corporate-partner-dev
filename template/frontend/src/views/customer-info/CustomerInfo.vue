<template>
  <div>
    <Container notitle>
      <div
        class="tw-flex sm:tw-justify-between sm:tw-flex-row tw-flex-col sm:tw-items-center sm:tw-pb-0 tw-pb-5"
      >
        <div
          class="tw-flex-grow tw-grid tw-grid-cols-1 sm:tw-border-r tw-pr-6 tw-mr-6 tw-text-base sm:tw-pt-0 tw-pt-8 sm:tw-order-first tw-order-last"
        >
        <span class="tw-text-xl tw-font-medium">
          <InlineDisplay :title="t('title.customerName')+':'" :emptyMessage="!identifier.fullname" size="custom">
            <span>
              {{ identifier.fullname }}
            </span>
          </InlineDisplay>
        </span>
        
        </div>
        <div class="tw-flex tw-justify-center">
          <SelectButton v-model="section" :options="sectionOptions" />
        </div>
      </div>
    </Container>
    <template v-if="section === 'info'">
      <CustomerAffiliate />
      <CustomerDetail :key="customer.id" :data="customer" />
      <HealthDetail :key="customer.id" :data="customer" />
    </template>
    <template v-else-if="section === 'kits'">
      <RegisteredKits />
    </template>
    <template v-else-if="section === 'consent'">
      <ConsentInfo />
    </template>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'
import ConsentInfo from './components/ConsentInfo.vue'
import RegisteredKits from './components/RegisteredKits.vue'
import Container from '@/components/Container.vue'
import CustomerDetail from './components/CustomerDetail.vue'
import CustomerAffiliate from '../customer-affiliates/CustomerAffiliate.vue'
import HealthDetail from './components/HealthDetail.vue'
import InlineDisplay from '@/components/InlineDisplay.vue'
import SelectButton from '@/components/SelectButton.vue'

import { ICustomerIdentifier, ICustomerProfile } from '@/types/data'

import {
  CUSTOMER_IDENTIFIER_INIT_STATE,
  CUSTOMER_PROFILE_FORM_INIT_STATE,
} from '@/assets/default'

import { useRoute } from 'vue-router'
const route = useRoute()
import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Customer Info --------------------------------------------------

const customer = ref<ICustomerProfile>({ ...CUSTOMER_PROFILE_FORM_INIT_STATE })
const identifier = ref<ICustomerIdentifier>({ ...CUSTOMER_IDENTIFIER_INIT_STATE })

import { getCustomerInfo } from '@/modules/customer'
import { getFullname, getTitleI18N } from '@/utils/profile'
async function initCustomerInfo() {
  const result = await getCustomerInfo(parseInt(route.params.id as string))
  customer.value = result
  identifier.value = { hn: result.hn, fullname: t(`${getTitleI18N(result)}`)  + " " + getFullname(result) }
}
initCustomerInfo()

// ----------------------------------------------------------------

import { useSection } from '@/composables/section'
const { section } = useSection('info')

// Section selector
const sectionOptions = [
  { title: 'title.customerInfo', value: 'info' },
  { title: 'title.kits', value: 'kits' },
]
</script>
