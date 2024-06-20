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

import { useFormatter } from '@/composables/formatter'
const { appendNameTitle } = useFormatter()

// Customer Info --------------------------------------------------

import {
  storedCustomer,
  clearRegistrationStoreAndPersist,
  initCustomerStore,
  storedCustomerIdentifier,
} from '@/stores/kitRegistration'

const identifier = computed(() => storedCustomerIdentifier.value)

async function initCustomer() {
  const isExistingCustomerDataNotLoad = !storedCustomer.value.hn && route.query.cid
  if (isExistingCustomerDataNotLoad) await initCustomerStore(parseInt(route.query.cid as string))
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

// ----------------------------------------------------------------

// Data Cleaner ---------------------------------------------------

const INITIAL_ROUTES = ['registerExisting', 'registerNewAdult', 'ageRange']

// Every time the route changes, we need to clear it if it's one of the initial routes
watch(
  () => route.name,
  (routeName) => INITIAL_ROUTES.includes(routeName as string) && clearRegistrationStoreAndPersist(),
  { immediate: true }
)

// ----------------------------------------------------------------
</script>
