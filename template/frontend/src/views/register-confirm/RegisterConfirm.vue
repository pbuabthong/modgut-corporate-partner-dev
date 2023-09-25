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
      @click="confirming = true"
      buttonType="rightSlash"
      :label="t('common.save')"
      icon="fa-solid fa-caret-right"
      rounded
      class="c-btn-pri"
    />
  </div>
  <Dialog
    :visible="true"
    noLabel="common.cancel"
    yesLabel="common.submit"
    type="warning"
    @confirm="submit"
  >
    <div class="tw-text-center">
      <div class="tw-font-medium tw-mb-6">
        {{ t('instruction.confirmCustomerProfileOnKitRegister[0]') }}
      </div>
      <div class="tw-text-slate-500">
        {{ t('common.ps') }}: {{ t('instruction.confirmCustomerProfileOnKitRegister[1]') }}
      </div>
    </div>
  </Dialog>
</template>
<script setup lang="ts">
import { reactive, ref } from 'vue'
import CustomerDetail from '../customer-info/components/CustomerDetail.vue'
import HealthDetail from '../customer-info/components/HealthDetail.vue'
import Button from '@/components/Button.vue'
import Dialog from '@/components/Dialog.vue'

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

const confirming = ref(false)

async function submit() {
  const body = { ...registration, ...customer }
  try {
    const result = await axios.post('/api/kit/register', body, getCSRFConfig())
  } catch (error) {
    // TODO: handle error
    console.error(error)
  }
}

// ---------------------------------------------------------

function handlePrevious() {
  if (!customer.id) return router.push({ name: 'register' })
  router.push({ name: 'kitRegistration', query: { cid: customer.id } })
}
</script>
