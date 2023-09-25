<template>
  <CustomerDetail v-model:data="customer" isConfirm editable />
  <HealthDetail v-model:data="customer" editable />
  <div class="tw-flex tw-justify-between tw-items-center">
    <Button
      @click="handlePrevious"
      buttonType="leftSlash"
      :label="t('common.previous')"
      icon="fa-solid fa-caret-left"
      rounded
      class="c-btn-slate"
    />
    <Button
      @click="handleConfirm"
      buttonType="rightSlash"
      :label="t('common.save')"
      icon="fa-solid fa-caret-right"
      rounded
      class="c-btn-pri"
    />
  </div>
  <ConfirmDialog ref="confirmDialog" @confirm="submit" />
  <CompleteDialog ref="completeDialog" @next="router.push({ name: 'registerKitComplete' })" />
</template>
<script setup lang="ts">
import { reactive, ref } from 'vue'
import CustomerDetail from '../customer-info/components/CustomerDetail.vue'
import HealthDetail from '../customer-info/components/HealthDetail.vue'
import Button from '@/components/Button.vue'
import ConfirmDialog from './components/ConfirmDialog.vue'
import CompleteDialog from './components/CompleteDialog.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

// Customer Data -------------------------------------------

import { testKitRegistrationStore } from '@/stores/kit'
const registration = reactive({ ...testKitRegistrationStore.registration })
const customer = reactive({ ...testKitRegistrationStore.customer })

// ---------------------------------------------------------

// Submit registration -------------------------------------

import axios from 'axios'
import { getCSRFConfig } from '@/utils/auth'

const confirmDialog = ref()
const completeDialog = ref()

function handleConfirm() {
  confirmDialog.value.visible = true
}

async function submit() {
  const body = { ...registration, ...customer }
  try {
    // const result = await axios.post('/api/kit/register', body, getCSRFConfig())
    completeDialog.value.visible = true
  } catch (error) {
    // TODO: handle error
    console.error(error)
  }
}

// ---------------------------------------------------------

function handlePrevious() {
  if (!customer.id) return router.push({ name: 'register' })
  router.push({ name: 'registerKit', query: { cid: customer.id } })
}
</script>
