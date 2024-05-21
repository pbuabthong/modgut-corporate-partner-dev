<template>
  <BoxDisplay v-if="data.length" :data="data" width="6rem" :linebreak="props.linebreak" />
</template>
<script lang="ts" setup>
import { computed } from 'vue'

import BoxDisplay from '@/components/BoxDisplay.vue'

import { ICustomerIdentifier } from '@/types/data'

const props = defineProps({
  linebreak: { type: Boolean, default: false },
  useRegistrationPersist: { type: Boolean, default: false },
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

import { customerRegistrationIdentifier, refreshCustomerStore } from '@/stores/customer'
import { getRegistrationPersist } from '@/stores/kit'

const identifier = computed<ICustomerIdentifier>(() => {
  if (props.useRegistrationPersist) {
    const persistedCustomerRegistration = getRegistrationPersist()?.customer
    if (persistedCustomerRegistration) {
      return {
        hn: persistedCustomerRegistration.hn,
        fullname: `${persistedCustomerRegistration.first_name} ${persistedCustomerRegistration.last_name}`,
      }
    }
  }
  return {
    hn: route.name != 'registerExisting' ? customerRegistrationIdentifier.value.hn : '',
    fullname: route.name != 'registerExisting' ? customerRegistrationIdentifier.value.fullname : '',
  }
})

async function initCustomer() {
  if (!identifier.value.hn && route.query.cid) {
    await refreshCustomerStore(parseInt(route.query.cid as string))
  }
}

initCustomer()

// -----------------------------------------------------------------
</script>
