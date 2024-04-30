<template>
  <BoxDisplay :data="data" width="6rem" :linebreak="linebreak" />
</template>
<script lang="ts" setup>
import { computed, ref } from 'vue'

import BoxDisplay from '@/components/BoxDisplay.vue'

import { CUSTOMER_IDENTIFIER_INIT_STATE } from '@/assets/default'

defineProps({
  linebreak: { type: Boolean, default: false },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Data -----------------------------------------------------------

const data = computed(() => [
  [t('title.customerName'), identifier.value.fullname],
  [t('title.hn'), identifier.value.hn],
])

// ----------------------------------------------------------------

// Customer Info --------------------------------------------------
import { useRoute } from 'vue-router'
const route = useRoute()

import { getPersistCustomer, setPersistCustomer, clearPersistCustomer } from '@/stores/customer'

import { ICustomerIdentifier } from '@/types/data'

const identifier = ref<ICustomerIdentifier>({ ...CUSTOMER_IDENTIFIER_INIT_STATE })

const cid = route.query.cid
async function initCustomerInfo() {
  if (!getPersistCustomer() || getPersistCustomer().id != cid) {
    clearPersistCustomer()
    setPersistCustomer(parseInt(cid as string))
  }
  const result = getPersistCustomer()
  identifier.value = { hn: result.hn, fullname: result.fullname }
}
initCustomerInfo()

// -----------------------------------------------------------------
</script>
