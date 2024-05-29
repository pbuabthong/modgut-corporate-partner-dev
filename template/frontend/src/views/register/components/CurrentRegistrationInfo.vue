<template>
  <BoxDisplay v-if="data.length" :data="data" width="6rem" :linebreak="linebreak" />
</template>
<script lang="ts" setup>
import { computed } from 'vue'

import BoxDisplay from '@/components/BoxDisplay.vue'

import { ICustomerIdentifier } from '@/types/data'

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
    [t('title.birthDate'), identifier.value.dob],
    [
      t('title.hn'),
      route.query.isExistingCustomer == '1' && route.query.hn
        ? (route.query.hn as string)
        : identifier.value.hn,
    ],
    [t('id.kit'), route.query.htid as string],
  ].filter((item) => item[1])
)

// ----------------------------------------------------------------

// Customer Info --------------------------------------------------

import { customerRegistrationIdentifier, refreshCustomerStore } from '@/stores/customer'
import { registrationStore } from '@/stores/kit'
const minor = registrationStore.customer

const identifier = computed<ICustomerIdentifier>(() => ({
  hn:
    route.name != 'registerExisting'
      ? customerRegistrationIdentifier.value.hn
        ? customerRegistrationIdentifier.value.hn
        : minor.hn
      : '',
  fullname:
    route.name != 'registerExisting'
      ? customerRegistrationIdentifier.value.fullname
        ? customerRegistrationIdentifier.value.fullname
        : minor.first_name + ' ' + minor.last_name 
      : '',
  dob:
    route.name != 'registerExisting'
      ? customerRegistrationIdentifier.value.dob
        ? customerRegistrationIdentifier.value.dob
        : minor.dob
      : '',
}))

async function initCustomer() {
  if (!identifier.value.hn && route.query.cid) {
    await refreshCustomerStore(parseInt(route.query.cid as string))
  }
}

initCustomer()

// -----------------------------------------------------------------
</script>
