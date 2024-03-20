<template>
  <BoxDisplay :data="data" width="8rem" :linebreak="linebreak" />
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

const data = computed(() => [
  [t('title.customerName'), identifier.value.fullname],
  [t('title.hn'), identifier.value.hn],
])

// ----------------------------------------------------------------

// Customer Info --------------------------------------------------

import { ICustomerIdentifier } from '@/types/data'
import { getFullname } from '@/utils/profile'

import { useCustomer } from '@/composables/customer'
const { getCustomerInfo } = useCustomer()

const identifier = ref<ICustomerIdentifier>({ ...CUSTOMER_IDENTIFIER_INIT_STATE })

async function initCustomerInfo() {
  const result = await getCustomerInfo(parseInt(route.query.cid as string))
  identifier.value = { hn: result.hn, fullname: getFullname(result) }
}
initCustomerInfo()

// -----------------------------------------------------------------
</script>
