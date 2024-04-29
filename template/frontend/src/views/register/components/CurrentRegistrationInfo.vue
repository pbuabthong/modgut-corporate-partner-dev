<template>
  <BoxDisplay v-if="data.length" :data="data" width="6rem" :linebreak="linebreak" />
</template>
<script lang="ts" setup>
import { computed, ref } from 'vue'

import BoxDisplay from '@/components/BoxDisplay.vue'

import { CUSTOMER_IDENTIFIER_INIT_STATE } from '@/assets/default'

defineProps({
  linebreak: { type: Boolean, default: false },
})

import { useRoute } from 'vue-router'
const route = useRoute()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Data -----------------------------------------------------------

const data = computed(() =>
  [
    [t('title.customerName'), identifier.value.fullname],
    [t('title.hn'), identifier.value.hn],
    [t('id.kit'), route.query.htid as string],
  ].filter((item) => item[1])
)

// ----------------------------------------------------------------

// Customer Info --------------------------------------------------
import { getPersistCustomer, setPersistCustomer, clearPersistCustomer } from '@/stores/customer'

import { ICustomerIdentifier } from '@/types/data'

const identifier = ref<ICustomerIdentifier>({ ...CUSTOMER_IDENTIFIER_INIT_STATE })

async function initCustomerInfo() {
  const cid = parseInt(route.query.cid as string)
  if (!cid) return
  if (!getPersistCustomer() || getPersistCustomer().id != cid ) {
    clearPersistCustomer()
    await setPersistCustomer(cid)
  }
  const result = await getPersistCustomer()
  identifier.value = { hn: result.hn, fullname: result.fullname }
}
initCustomerInfo()

// -----------------------------------------------------------------
</script>
