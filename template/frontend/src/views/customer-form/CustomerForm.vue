<template>
  <div>
    <Message v-if="!isEditable" :severity="displayMessage.severity" :closable="false">
      {{ displayMessage.message }}
    </Message>
    <CustomerDetail :data="customer" :editable="isEditable" />
    <HealthDetail :data="customer" :editable="isEditable" />
  </div>
</template>
<script lang="ts" setup>
import { computed, ref } from 'vue'

import CustomerDetail from '../customer-info/components/CustomerDetail.vue'
import HealthDetail from '../customer-info/components/HealthDetail.vue'
import Message from 'primevue/message'

import { ICustomerProfile } from '@/types/data'
import { CUSTOMER_PROFILE_FORM_INIT_STATE } from '@/assets/default'

import { useRoute } from 'vue-router'
const route = useRoute()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage({
  severity: 'warn',
  message: t('instruction.notAllowThirdPartyToEditCustomerData'),
  isShown: false,
})

// Customer Data --------------------------------------------------

import { useCustomer } from '@/composables/customer'
const { getCustomerInfo } = useCustomer()

const customer = ref<ICustomerProfile>({ ...CUSTOMER_PROFILE_FORM_INIT_STATE })

const isEditable = computed(() => customer.value.allow_edit_by_third_party)

async function initCustomerInfo() {
  const cid = parseInt(route.params.id as string)
  customer.value = await getCustomerInfo(cid)
}
initCustomerInfo()

// ----------------------------------------------------------------
</script>
