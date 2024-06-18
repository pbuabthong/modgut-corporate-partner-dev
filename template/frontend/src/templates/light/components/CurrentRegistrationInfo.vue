<template>
  <div>
    <BoxDisplay
      v-if="
        identifier.parent_fullname != ' ' &&
        identifier.parent_fullname &&
        route.name != 'registerNewParent'
      "
      :data="parentData"
      width="6rem"
      :linebreak="linebreak"
      class="tw-mb-2 tw-bg-sky-50"
    />
    <BoxDisplay v-if="data.length" :data="data" width="6rem" :linebreak="linebreak" />
  </div>
</template>
<script lang="ts" setup>
import { computed, watch } from 'vue'

import BoxDisplay from '@/components/BoxDisplay.vue'

import { formatDate } from '@/utils/date'

defineProps({
  linebreak: { type: Boolean, default: false },
})

import { useRoute } from 'vue-router'
const route = useRoute()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Customer Info --------------------------------------------------

import {
  customerRegistrationIdentifier,
  getCustomerBasicInfo,
  clearCustomerStore,
} from '@/stores/customer'
import { registrationStore, clearRegistrationStoreAndPersist } from '@/stores/kit'

import { useCustomer } from '@/composables/customer'
const { formatRegistrationIdentifer } = useCustomer()

// const HIDDEN_ROUTE_NAMES = ['registerExisting', 'registerAgeRange', 'registerNewMinor']

const identifier = computed(() => {
  if (registrationStore.customer.id) return formatRegistrationIdentifer(registrationStore.customer)
  return customerRegistrationIdentifier.value
})

async function initCustomer() {
  if (!customerRegistrationIdentifier.value.hn && route.query.cid) {
    await getCustomerBasicInfo(parseInt(route.query.cid as string))
  }
}

initCustomer()

// -----------------------------------------------------------------

// Data ------------------------------------------------------------

const data = computed(() =>
  [
    [
      identifier.value.parent_fullname ? t('title.minorName') : t('title.customerName'),
      appendNameTitle(identifier.value.fullname, identifier.value.titleI18N),
    ],
    [t('title.birthDate'), formatDate(identifier.value.dob) || ''],
    [
      t('title.hn'),
      route.query.isExistingCustomer == '1' && route.query.hn
        ? (route.query.hn as string)
        : identifier.value.hn,
    ],
    [t('id.kit'), route.query.htid as string],
  ].filter((item) => item[1])
)

const parentData = computed(() =>
  [
    [
      t('title.parentName'),
      appendNameTitle(identifier.value.parent_fullname, identifier.value.parent_titleI18N),
    ],
  ].filter((item) => item[1])
)

function appendNameTitle(
  fullname: string | null | undefined,
  titleI18n: string | null | undefined
) {
  if (!fullname) return ''
  return titleI18n ? `${t(titleI18n)} ${fullname}` : fullname
}

// ----------------------------------------------------------------

// Data Cleaner ---------------------------------------------------

const INITIAL_ROUTES = ['registerExisting', 'registerNewAdult', 'registerNewMinor']

// Every time the route changes, we need to clear it if it's one of the initial routes
watch(
  () => route.name,
  (routeName) => {
    if (INITIAL_ROUTES.includes(routeName as string)) {
      clearRegistrationStoreAndPersist()
      clearCustomerStore()
    }
  },
  { immediate: true }
)

// ----------------------------------------------------------------
</script>
