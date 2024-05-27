<template>
  <BoxDisplay :data="data" width="6rem" :linebreak="linebreak" />
</template>
<script lang="ts" setup>
import { computed } from 'vue'

import BoxDisplay from '@/components/BoxDisplay.vue'

import { ICustomerIdentifier } from '@/types/data'

defineProps({
  linebreak: { type: Boolean, default: false },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Data -----------------------------------------------------------

const data = computed(() => [
  [t('title.customerName'), identifier.value.fullname],
  [t('title.hn'), identifier.value.hn],
  [t('title.birthDate'), identifier.value.dob]
])

// ----------------------------------------------------------------

// Customer Info --------------------------------------------------

import { customerRegistrationIdentifier } from '@/stores/customer'

const identifier = computed<ICustomerIdentifier>(() => ({
  hn: customerRegistrationIdentifier.value.hn,
  fullname: customerRegistrationIdentifier.value.fullname,
  dob: customerRegistrationIdentifier.value.dob,
}))

// -----------------------------------------------------------------
</script>
