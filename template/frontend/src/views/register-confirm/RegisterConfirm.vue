<template>
  <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
    {{ displayMessage.message }}
  </Message>
  <CustomerDetail
    :data="customer"
    @update:data="updateCustomerData"
    :validationError="validationError"
    :isIncompleteProfile="isIncompleteProfile"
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
    :registration="storedRegistration"
    :kit="storedKitPackage"
    :customer="customer"
    @confirm="submit"
  />
</template>
<script setup lang="ts">
import { onBeforeMount, ref } from 'vue'

import CustomerDetail from '../customer-info/components/CustomerDetail.vue'
import HealthDetail from '../customer-info/components/HealthDetail.vue'
import Button from '@/components/Button.vue'
import ConfirmDialog from './components/ConfirmDialog.vue'
import CompleteDialog from './components/CompleteDialog.vue'
import Message from 'primevue/message'

import { ICustomerProfile } from '@/types/data'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

import { useRouteMetadata } from '@/composables/routeMetadata'
const { lastRouteName } = useRouteMetadata()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

// Kit Registration Data -----------------------------------

import { storedCustomer, storedRegistration, storedKitPackage } from '@/stores/kitRegistration'

import { CUSTOMER_PROFILE_FORM_INIT_STATE } from '@/defaults/customer'

const refreshedCustomer = ref<ICustomerProfile>({ ...CUSTOMER_PROFILE_FORM_INIT_STATE })
const customerId = storedCustomer.value?.id
const customer = ref<ICustomerProfile>({ ...CUSTOMER_PROFILE_FORM_INIT_STATE })
const isIncompleteProfile = ref<boolean>(false)

onBeforeMount(async () => {
  // Get customer info
  if (customerId) {
    refreshedCustomer.value = await refreshCustomerStore(customerId)
  }

  //Check incomplete profile
  isIncompleteProfile.value = [null, ''].includes(refreshedCustomer.value.dob)

  if (!('have_underlying_disease' in storedCustomer.value)) {
    customer.value = JSON.parse(
      JSON.stringify(refreshedCustomer.value ? refreshedCustomer.value : storedCustomer.value)
    )
  } else customer.value = { ...CUSTOMER_PROFILE_FORM_INIT_STATE, ...storedCustomer.value }

  storeCustomerProfile()
})

// Update the customer data from emits
// TODO: use v-model instead, but it's not working for now
function updateCustomerData(data: ICustomerProfile) {
  Object.assign(customer, data)
}

// ---------------------------------------------------------

// Submit registration -------------------------------------

import axios, { AxiosError } from 'axios'
import { ValidationError } from 'joi'

import { getCSRFConfig } from '@/utils/auth'
import { validateCustomer } from '@/views/customer-info/validators/customer'

import { scrollToTop } from '@/utils/screen'

import { refreshCustomerStore } from '@/stores/customer'

import { useDirty } from '@/composables/dirty'
const { setDirty, clearDirty } = useDirty()
setDirty()

const validationError = ref<ValidationError>()

const confirmDialog = ref()
const completeDialog = ref()

function handleGoBack() {
  storeCustomerProfile()
  clearDirty()
  router.go(-1)
}

function handleConfirm() {
  confirmDialog.value.visible = true
}

function handleComplete() {
  clearDirty()
  router.push({
    name: 'registerKitComplete',
    query: { htid: storedRegistration.value.hash_code },
  })
}

// Store edited customer profile
function storeCustomerProfile() {
  storedCustomer.value = JSON.parse(JSON.stringify(customer.value))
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
    const isMinorRegistration = !!customer.value.parent_id
    const validation = validateCustomer(customer.value, isMinorRegistration)
    if (validation.error) throw validation.error

    // Send registration request
    const body = JSON.parse(JSON.stringify({ ...storedRegistration.value, ...customer.value }))
    await axios.post('/api/kit/register', body, getCSRFConfig())

    // Show complete dialog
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

// If the registration not coming from the register kit page, submit the registration automatically
if (lastRouteName.value !== 'registerKit') submit()

// ---------------------------------------------------------
</script>
