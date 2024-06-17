<!-- <template>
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
import { computed } from 'vue'

import BoxDisplay from '@/components/BoxDisplay.vue'

import { ICustomerIdentifier } from '@/types/data'
import { formatDate } from '@/utils/date'

defineProps({
  linebreak: { type: Boolean, default: false },
})

import { useRoute } from 'vue-router'
const route = useRoute()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Customer Info --------------------------------------------------

import { customerRegistrationIdentifier, refreshCustomerStore } from '@/stores/customer'
import { registrationStore } from '@/stores/kit'
const minor = registrationStore.customer

const HIDDEN_ROUTE_NAMES = ['registerExisting', 'registerAgeRange', 'registerNewMinor']

const isHidden = computed(() => HIDDEN_ROUTE_NAMES.includes(route.name as string))

const getIdentifierValue = (key: keyof ICustomerIdentifier) => {
  if (!isHidden.value) {
    return customerRegistrationIdentifier.value[key] || minor[key] || ''
  }
  return ''
}

const identifier = computed<ICustomerIdentifier>(() => ({
  hn: getIdentifierValue('hn'),
  titleI8N: getIdentifierValue('titleI8N'),
  fullname:
    getIdentifierValue('fullname') ||
    (!isHidden.value && (minor.first_name ? `${minor.first_name} ${minor.last_name}` : '')),
  dob: getIdentifierValue('dob'),
  parent_titleI8N: getIdentifierValue('parent_titleI8N'),
  parent_fullname: getIdentifierValue('parent_fullname'),
}))

async function initCustomer() {
  if (!identifier.value.hn && route.query.cid) {
    await refreshCustomerStore(parseInt(route.query.cid as string))
  }
}

initCustomer()

// -----------------------------------------------------------------

// Data -----------------------------------------------------------

const data = computed(() =>
  [
    [
      identifier.value.parent_fullname ? t('title.minorName') : t('title.customerName'),
      identifier.value.titleI8N
        ? `${t(identifier.value.titleI8N)} ${identifier.value.fullname}`
        : identifier.value.fullname,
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
      identifier.value.titleI8N
        ? `${t(identifier.value.parent_titleI8N)} ${identifier.value.parent_fullname}`
        : identifier.value.parent_fullname,
    ],
  ].filter((item) => item[1])
)

// ----------------------------------------------------------------
</script> -->

<template>
  <div></div>
</template>

<script lang="ts" setup>
// TODO: Registration Info Card
</script>
