<template>
  <BoxDisplay v-if="data.length" :data="data" width="12rem" :linebreak="linebreak" />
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

import { ICustomerIdentifier } from '@/types/data'
import { getFullname } from '@/utils/profile'

import { useCustomer } from '@/composables/customer'
const { getCustomerInfo } = useCustomer()

const identifier = ref<ICustomerIdentifier>({ ...CUSTOMER_IDENTIFIER_INIT_STATE })

async function initCustomerInfo() {
  // Get customer ID from route, do nothing if not found
  const cid = parseInt(route.query.cid as string)
  if (!cid) return
  // Get customer info from API
  const result = await getCustomerInfo(cid)
  identifier.value = { hn: result.hn, fullname: getFullname(result) }
}
initCustomerInfo()

// -----------------------------------------------------------------
</script>
