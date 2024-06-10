<template>
  <BoxDisplay
    v-if="parentData && identifier.parent_title18N != 'nameTitle.' && identifier.parent_fullname"
    :data="parentData"
    width="6rem"
    :linebreak="linebreak"
    class="tw-mb-2 tw-bg-sky-50"
  />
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
  [
    identifier.value.parent_fullname != '' ? t('title.minorName') : t('title.customerName'),
    `${identifier.value.title18N} ${identifier.value.fullname}`,
  ],
  [t('title.birthDate'), identifier.value.dob],
  [t('title.hn'), identifier.value.hn],
])

const parentData = computed(() => [
  [
    t('title.parentName'),
    `${identifier.value.parent_title18N} ${identifier.value.parent_fullname}`,
  ],
])

// ----------------------------------------------------------------

// Customer Info --------------------------------------------------

import { customerRegistrationIdentifier } from '@/stores/customer'

const identifier = computed<ICustomerIdentifier>(() => ({
  hn: customerRegistrationIdentifier.value.hn,
  title18N: t(customerRegistrationIdentifier.value.title18N),
  fullname: customerRegistrationIdentifier.value.fullname,
  dob: customerRegistrationIdentifier.value.dob,
  parent_title18N: t(customerRegistrationIdentifier.value.parent_title18N),
  parent_fullname: customerRegistrationIdentifier.value.parent_fullname,
}))

// -----------------------------------------------------------------
</script>
