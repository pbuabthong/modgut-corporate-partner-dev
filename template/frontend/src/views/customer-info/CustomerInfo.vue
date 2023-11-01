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
  </div>
</template>
<script lang="ts" setup>
import { ref, watch } from 'vue'
import { mask } from '@/utils/mask'

import RegisteredKits from './components/RegisteredKits.vue'
import Container from '@/components/Container.vue'
import CustomerDetail from './components/CustomerDetail.vue'
import HealthDetail from './components/HealthDetail.vue'
import InlineDisplay from '@/components/InlineDisplay.vue'
import SelectButton from '@/components/SelectButton.vue'

import { ICustomerIdentifier, ICustomerProfile } from '@/types/data'

import {
  CUSTOMER_IDENTIFIER_INITIATE_STATE,
  CUSTOMER_PROFILE_FORM_INITIATE_STATE,
  MASK_HN,
} from '@/assets/default'

import { useRoute, useRouter } from 'vue-router'
const route = useRoute()
const router = useRouter()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Customer Info --------------------------------------------------

const customer = ref<ICustomerProfile>({ ...CUSTOMER_PROFILE_FORM_INITIATE_STATE })
const identifier = ref<ICustomerIdentifier>({ ...CUSTOMER_IDENTIFIER_INITIATE_STATE })

import { getCustomerInfo } from '@/modules/customer'
import { getFullname } from '@/utils/profile'
async function initCustomerInfo() {
  const result = await getCustomerInfo(parseInt(route.params.id as string))
  customer.value = result
  identifier.value = { hn: result.hn, fullname: getFullname(result) }
}
initCustomerInfo()

// ----------------------------------------------------------------

// Section selector
const sectionOptions = [
  { title: 'title.customerInfo', value: 'info' },
  { title: 'title.kits', value: 'kits' },
]
const section = ref((route.query.section as string) || '')
// Watch change of the section from the selector and update the query
watch(section, (val) => router.replace({ query: { section: val } }))
watch(
  () => route.query.section,
  (val) => (section.value = val as string)
)
// Redirect to info section if no section is specified
if (!route.query.section) router.replace({ query: { section: 'info' } })
</script>
