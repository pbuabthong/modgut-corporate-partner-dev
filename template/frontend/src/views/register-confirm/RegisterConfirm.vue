<template>
  <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
    {{ displayMessage.message }}
  </Message>
  <CustomerDetail
    :data="customer"
    @update:data="updateCustomerData"
    :validationError="validationError"
    isConfirm
    editable
  />
  <HealthDetail
    :data="customer"
    @update:data="updateCustomerData"
    :validationError="validationError"
    editable
  />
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

import { INITIAL_DISPLAY_STATE } from '@/assets/default'

import CustomerDetail from '../customer-info/components/CustomerDetail.vue'
import HealthDetail from '../customer-info/components/HealthDetail.vue'
import Button from '@/components/Button.vue'
import ConfirmDialog from './components/ConfirmDialog.vue'
import CompleteDialog from './components/CompleteDialog.vue'
import Message from 'primevue/message'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

// Customer Data -------------------------------------------

import { clearPersist, testKitRegistrationStore, restore } from '@/stores/kit'
const registration = reactive<ITestKitRegistration>({ ...testKitRegistrationStore.registration })
const customer = reactive<ICustomerProfile>(
  JSON.parse(JSON.stringify(testKitRegistrationStore.customer))
)

// Update the customer data from emits
// TODO: use v-model instead, but it's not working for now
function updateCustomerData(data: ICustomerProfile) {
  Object.assign(customer, data)
}

// Initialize form data from persisted data
restore()
Object.assign(registration, { ...testKitRegistrationStore.registration })
Object.assign(customer, JSON.parse(JSON.stringify(testKitRegistrationStore.customer)))

// ---------------------------------------------------------

// Submit registration -------------------------------------

import axios, { AxiosError } from 'axios'
import { getCSRFConfig } from '@/utils/auth'
import { ICustomerProfile, ITestKitRegistration } from '@/types/data'
import { ValidationError } from 'joi'
import { validateCustomer } from '@/views/customer-info/validators/customer'
import { scrollToTop } from '@/utils/screen'
import { getResponseErrorMessage } from '@/utils/error'

const validationError = ref<ValidationError>()
const displayMessage = reactive({ ...INITIAL_DISPLAY_STATE })

const confirmDialog = ref()
const completeDialog = ref()

function handleConfirm() {
  confirmDialog.value.visible = true
}

async function submit() {
  const body = JSON.parse(JSON.stringify({ ...registration, ...customer }))
  validationError.value = undefined
  try {
    const validation = validateCustomer(customer)
    if (validation.error) throw validation.error
    displayMessage.isShown = false
    const result = await axios.post('/api/kit/register', body, getCSRFConfig())
    // Handle status 203 (Changed, need re-consent), route to consent page, otherwise show complete dialog and clear persist test kit registration data
    if (result.status === 203) return router.push({ name: 'consentTypes', query: { cid: customer.id } })
    completeDialog.value.visible = true
    clearPersist()
  } catch (error) {
    displayMessage.severity = 'error'
    if (error instanceof ValidationError) {
      validationError.value = error
      scrollToTop()
      displayMessage.message = `${t('error.invalidCustomerProfile')} (${error.message})`
    } else if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.message = e.isI18n ? t(e.message) : e.message
    } else {
      // TODO: Handle other errors
    }
    displayMessage.isShown = true
  }
}

// ---------------------------------------------------------

function handlePrevious() {
  if (!customer.id) return router.push({ name: 'register' })
  router.push({ name: 'registerKit', query: { cid: customer.id } })
}
</script>
