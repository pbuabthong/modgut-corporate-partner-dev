<template>
  <div>
    <Container notitle>
      <div
        class="tw-flex sm:tw-justify-between sm:tw-flex-row tw-flex-col sm:tw-items-center sm:tw-pb-0 tw-pb-5"
      >
        <div
          class="tw-flex-grow tw-grid tw-grid-cols-1 sm:tw-border-r tw-pr-6 tw-mr-6 tw-text-base sm:tw-pt-0 tw-pt-8 sm:tw-order-first tw-order-last"
        >
          <InlineDisplay :title="t('title.hn')" :emptyMessage="!identifier.hn" class="tw-pb-3">
            {{ mask(identifier.hn, MASK_HN) }}
          </InlineDisplay>
          <InlineDisplay :title="t('title.fullname')" :emptyMessage="!identifier.fullname">
            {{ identifier.fullname }}
          </InlineDisplay>
        </div>
        <div class="tw-flex tw-justify-center">
          <SelectButton v-model="section" :options="sectionOptions" />
        </div>
      </div>
    </Container>
    <template v-if="section === 'info'">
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
import { mask } from '@/utils/mask'
import ConsentInfo from './components/ConsentInfo.vue'
import RegisteredKits from './components/RegisteredKits.vue'
import Container from '@/components/Container.vue'
import CustomerDetail from './components/CustomerDetail.vue'
import HealthDetail from './components/HealthDetail.vue'
import InlineDisplay from '@/components/InlineDisplay.vue'
import SelectButton from '@/components/SelectButton.vue'

import { ICustomerIdentifier, ICustomerProfile } from '@/types/data'

import {
  CUSTOMER_IDENTIFIER_INIT_STATE,
  CUSTOMER_PROFILE_FORM_INIT_STATE,
  MASK_HN,
} from '@/assets/default'

import { useRoute } from 'vue-router'
const route = useRoute()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Customer Info --------------------------------------------------

const customer = ref<ICustomerProfile>({ ...CUSTOMER_PROFILE_FORM_INIT_STATE })
const identifier = ref<ICustomerIdentifier>({ ...CUSTOMER_IDENTIFIER_INIT_STATE })

import { getCustomerInfo } from '@/modules/customer'
import { getFullname } from '@/utils/profile'
async function initCustomerInfo() {
  const result = await getCustomerInfo(parseInt(route.params.id as string))
  customer.value = result
  identifier.value = { hn: result.hn, fullname: getFullname(result) }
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
