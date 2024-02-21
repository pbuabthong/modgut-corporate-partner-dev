<template>
  <div>
    <CustomerDetail :data="customer" :editable="isEditable" />
    <HealthDetail :data="customer" :editable="isEditable" />
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'

import CustomerDetail from '../customer-info/components/CustomerDetail.vue'
import HealthDetail from '../customer-info/components/HealthDetail.vue'

import { ICustomerProfile } from '@/types/data'
import { CUSTOMER_PROFILE_FORM_INIT_STATE } from '@/assets/default'

import { useRoute } from 'vue-router'
const route = useRoute()

// Customer Data --------------------------------------------------

import { useCustomer } from '@/composables/customer'
const { getCustomerInfo } = useCustomer()

const customer = ref<ICustomerProfile>({ ...CUSTOMER_PROFILE_FORM_INIT_STATE })

async function initCustomerInfo() {
  const cid = parseInt(route.params.id as string)
  customer.value = await getCustomerInfo(cid)
}
initCustomerInfo()

// ----------------------------------------------------------------

// Check Editable -------------------------------------------------

const isEditable = ref(false)

// ----------------------------------------------------------------
</script>
