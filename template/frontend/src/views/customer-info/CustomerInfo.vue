<template>
  <div>
    <Container notitle>
      <div
        class="tw-flex tw-flex-col lg:tw-flex-row tw-items-center lg:tw-justify-between"
      >
        <div
          class="tw-flex-grow tw-grid tw-grid-cols-1 lg:tw-border-r lg:tw-pr-6 lg:tw-mr-6 tw-text-base tw-pt-6 lg:tw-pt-0 lg:tw-order-first tw-order-last"
        >
          <InlineDisplay
            :title="`${t('title.customerName')}:`"
            :emptyMessage="!identifier.fullname"
            class="tw-text-xl tw-font-medium"
          >
            {{ identifier.fullname }}
          </InlineDisplay>
        </div>
        <SelectButton v-model="section" :options="sectionOptions" />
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

import { CUSTOMER_IDENTIFIER_INIT_STATE, CUSTOMER_PROFILE_FORM_INIT_STATE } from '@/assets/default'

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
  identifier.value = {
    hn: result.hn,
    fullname: t(`${getTitleI18N(result)}`) + ' ' + getFullname(result),
  }
}
initCustomerInfo()

// ----------------------------------------------------------------

import { useSection } from '@/composables/section'
const { section } = useSection('info')

// Section selector
const sectionOptions = [
  { title: 'title.customerInfo', value: 'info' },
  { title: 'title.kitsRegisteredShort', value: 'kits' },
]
</script>
