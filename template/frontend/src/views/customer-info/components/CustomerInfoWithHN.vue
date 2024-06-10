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
  [t('title.customerName'), `${identifier.value.title18N} ${identifier.value.fullname}`],
  [t('title.birthDate'), identifier.value.dob],
  [t('title.hn'), identifier.value.hn],
])

// ----------------------------------------------------------------

// Customer Info --------------------------------------------------

import { customerRegistrationIdentifier } from '@/stores/customer'

const identifier = computed<ICustomerIdentifier>(() => ({
  hn: customerRegistrationIdentifier.value.hn,
  title18N: t(customerRegistrationIdentifier.value.title18N),
  fullname: customerRegistrationIdentifier.value.fullname,
  dob: customerRegistrationIdentifier.value.dob,
  parent: customerRegistrationIdentifier.value.parent
}))

// -----------------------------------------------------------------
</script>
