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
      @click="handleGoBack"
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
  <CompleteDialog ref="completeDialog" @next="handleComplete" />
  <ConfirmDialog
    ref="confirmDialog"
    :registration="registration"
    :kit="kit_package"
    :customer="customer"
    @confirm="submit"
  />
</template>
<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'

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

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

// Customer Data -------------------------------------------

import {
  clearRegistrationStoreAndPersist,
  registrationStore,
  restoreRegistrationStore,
  storeRegistrationPersist,
} from '@/stores/kit'
const registration = ref<ITestKitRegistration>({ ...registrationStore.registration })
const kit_package = ref<ITestKitPackage>({ ...registrationStore.kit_package })
const customer = ref<ICustomerProfile>(JSON.parse(JSON.stringify(CUSTOMER_PROFILE_FORM_INIT_STATE)))
// Update the customer data from emits
// TODO: use v-model instead, but it's not working for now
function updateCustomerData(data: ICustomerProfile) {
  Object.assign(customer, data)
}

// get last route name
const lastRoute = computed(() => {
  const backUrl = router.options.history.state.back
  const route = router.resolve({ path: `${backUrl}` })
  return route.name
})

// Initialize form data from persisted data
onMounted(() => {
  restoreRegistrationStore()
  registration.value = { ...registrationStore.registration }
  kit_package.value = { ...registrationStore.kit_package }
  customer.value = JSON.parse(JSON.stringify(registrationStore.customer))
  if(lastRoute.value!='registerKit') submit()
})

// ---------------------------------------------------------

// Submit registration -------------------------------------

import axios, { AxiosError } from 'axios'
import { getCSRFConfig } from '@/utils/auth'
import { ICustomerProfile, ITestKitPackage, ITestKitRegistration } from '@/types/data'
import { ValidationError } from 'joi'
import { validateCustomer } from '@/views/customer-info/validators/customer'
import { scrollToTop } from '@/utils/screen'
import { CUSTOMER_PROFILE_FORM_INIT_STATE } from '@/defaults'
import { refreshCustomerStore } from '@/stores/customer'

import { useDirty } from '@/composables/dirty'
const { setDirty, clearDirty } = useDirty()
setDirty()

const validationError = ref<ValidationError>()

const confirmDialog = ref()
const completeDialog = ref()

function handleConfirm() {
  confirmDialog.value.visible = true
}

function handleComplete() {
  clearDirty()
  router.push({
    name: 'registerKitComplete',
    query: { htid: registrationStore.registration.hash_code },
  })
  clearRegistrationStoreAndPersist()
}

async function submit() {
  try {
    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // Clear validation error
    displayMessage.value.isShown = false
    validationError.value = undefined

    // Validate customer data
    const validation = validateCustomer(customer.value, customer.value.parent_id?'minor':'adult')
    if (validation.error) throw validation.error

    // Send registration request
    const body = JSON.parse(JSON.stringify({ ...registration.value, ...customer.value }))
    await axios.post('/api/kit/register', body, getCSRFConfig())

    // Show complete dialog and clear persisted data
    completeDialog.value.visible = true
  } catch (error) {
    displayMessage.value.severity = 'error'
    if (error instanceof ValidationError) {
      validationError.value = error
      scrollToTop()
      displayMessage.value.message = `${t('error.invalidCustomerProfile')}`
    } else if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      // Handle no active consent, route to consent page
      if (e.key === 'noActiveConsent') {
        //TODO: go to give consent modal
        storeCustomerProfile()
        if (customer.value.id) refreshCustomerStore(customer.value.id)
        clearDirty()
        return router.push({ name: 'consentTypes', query: { cid: customer.value.id } })
      }
      displayMessage.value.message = e.message
      scrollToTop()
    } else {
      console.error(error)
    }
    displayMessage.value.isShown = true
  } finally {
    setLoading(false)
  }
}

// ---------------------------------------------------------

// Store edited customer profile
function storeCustomerProfile() {
  Object.assign(registrationStore.customer, customer.value)
  storeRegistrationPersist()
}

function handleGoBack() {
  storeCustomerProfile()
  clearDirty()
  router.go(-1)
}
</script>
