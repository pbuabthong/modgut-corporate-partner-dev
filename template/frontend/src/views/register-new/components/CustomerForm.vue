<template>
  <div>
    <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
      {{ displayMessage.message }}
    </Message>
    <AffiliateCustomerForm
      :data="customer"
      :affiliate="affiliate"
      :validationError="validationError"
      @update:data="handleCustomerUpdate"
      @inputBlur="handleBlurInputBox"
    />
    <CustomerDetail
      :data="customer"
      @update:data="handleCustomerUpdate"
      @checkExisting="existingChecked = true"
      @selectExisting="existingSelected = true"
      @inputBlur="handleBlurInputBox"
      :validationError="validationError"
      editable
    />
    <HealthDetail
      :data="customer"
      @update:data="handleCustomerUpdate"
      :validationError="validationError"
      editable
    />
    <div class="tw-flex tw-justify-between tw-items-center">
      <Button
        @click="router.go(-1)"
        buttonType="leftSlash"
        :label="t('common.previous')"
        icon="fa-solid fa-caret-left"
        rounded
        class="c-btn-slate"
      />
      <Button
        @click="submit"
        buttonType="rightSlash"
        :label="t(route.name == 'registerNewMinor' ? 'common.next' : 'common.save')"
        icon="fa-solid fa-caret-right"
        :isLoading="isLoading"
        :disabled="isLoading || !existingChecked"
        rounded
        class="c-btn-pri"
      />
    </div>
    <ConfirmDialog
      ref="confirmDialog"
      :customer="customer"
      :affiliate="affiliate"
      @confirm="confirmSubmit"
    />
  </div>
</template>
<script lang="ts" setup>
import { onBeforeMount, reactive, ref, watch } from 'vue'
import axios, { AxiosError } from 'axios'
import { ValidationError } from 'joi'

import Message from 'primevue/message'
import Button from '@/components/Button.vue'
import CustomerDetail from '@/views/customer-info/components/CustomerDetail.vue'
import HealthDetail from '@/views/customer-info/components/HealthDetail.vue'
import AffiliateCustomerForm from './AffiliateCustomerForm.vue'
import ConfirmDialog from './ConfirmDialog.vue'

import { AFFILIATE_FORM_INIT_STATE, CUSTOMER_PROFILE_FORM_INIT_STATE } from '@/defaults'
import { IAffiliate, ICustomerProfile } from '@/types/data'
import { generateTemporaryIDNumber } from '@/utils/form'

const props = defineProps({
  errorMessage: { type: String, default: undefined },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useError } from '@/composables/error'
const { getResponseErrorMessage, convertToValidationError } = useError()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

// Get and show error message when create minor account unsuccessful
watch(
  () => props.errorMessage,
  (newErrorMessage) => {
    if (newErrorMessage) {
      displayMessage.value.severity = 'error'
      displayMessage.value.message = newErrorMessage
      displayMessage.value.isShown = true
    } else {
      displayMessage.value.isShown = false
    }
  },
  { immediate: true }
)

// Customer -------------------------------------------------------------

import {
  validateDuplicateIDCard,
  validateDuplicateHN,
  validateAgeMatchRegistration,
} from '@/views/customer-info/validators/customer'

const customer = reactive<ICustomerProfile>(
  JSON.parse(JSON.stringify(CUSTOMER_PROFILE_FORM_INIT_STATE))
)

// Handle customer information update
function handleCustomerUpdate(update: ICustomerProfile) {
  Object.assign(customer, update)
  clearDirty()
}

// Handle input box blur event
async function handleBlurInputBox(key: string) {
  switch (key) {
    case 'hn':
      const hnResult = await validateDuplicateHN(customer.hn)
      if (typeof hnResult === 'object') {
        console.error(hnResult)
        const ve = convertToValidationError(hnResult, key)
        validationError.value = ve
      }
      break
    case 'identification_card_number':
      const idResult = await validateDuplicateIDCard(customer.identification_card_number)
      if (typeof idResult === 'object') {
        console.error(idResult)
        const ve = convertToValidationError(idResult, key)
        validationError.value = ve
      }
      break
    case 'dob':
      const ageResult = validateAgeMatchRegistration(customer.dob, route.name as string)
      if (ageResult.error) validationError.value = ageResult.error
  }
}

// ----------------------------------------------------------------------

// Affiliate Info -------------------------------------------------------

import { accountAuthStore } from '@/stores/auth'

const affiliate = ref<IAffiliate>({ ...AFFILIATE_FORM_INIT_STATE })

// Get affiliate information from current user
async function initCurrentAffiliate() {
  if (!accountAuthStore.affiliate) return
  affiliate.value = accountAuthStore.affiliate
}
initCurrentAffiliate()

// ----------------------------------------------------------------------

// Unsaved changes ------------------------------------------------------

import { useDirty } from '@/composables/dirty'
const { setDirty, clearDirty } = useDirty()

watch(customer, () => setDirty())

// Handle successful leave for new customer
async function handleSuccessfulLeave(cid: number) {
  // Store the customer information
  storeCustomerProfile()

  // Clear dirty state and go to consent types page
  clearDirty()
  router.push({ name: 'consentTypes', query: { cid, ...route.query } })
}

// ----------------------------------------------------------------------

// Submit Form ----------------------------------------------------------

import { validateCustomer } from '@/views/customer-info/validators/customer'
import { getCSRFConfig } from '@/utils/auth'
import { scrollToTop } from '@/utils/screen'

const validationError = ref<ValidationError>()
const existingChecked = ref(false)
const existingSelected = ref(false)

const confirmDialog = ref()

async function submit() {
  try {
    // If existing customer is not checked, do nothing
    if (!existingChecked.value) return

    // Clear previous validation error and message
    validationError.value = undefined
    displayMessage.value.isShown = false

    // Auto generate customer ID
    customer.id = generateTemporaryIDNumber()

    // Validate customer information
    const isMinorRegistration = route.name === 'registerNewMinor'
    const validation = validateCustomer(customer, isMinorRegistration)
    if (validation.error) throw validation.error

    // On register minor profile, go to create parent profile
    if (route.name == 'registerNewMinor') goCreateParentProfile()
    // Otherwise, show confirm dialog
    else confirmDialog.value.visible = true
  } catch (error) {
    displayMessage.value.severity = 'error'
    console.error(error)
    if (error instanceof ValidationError) {
      validationError.value = error
      scrollToTop()
      displayMessage.value.message = t('error.invalidCustomerProfile')
    } else {
      displayMessage.value.message = t('error.unknown')
    }
    displayMessage.value.isShown = true
  }
}

// On register minor profile, go to create parent profile
async function goCreateParentProfile() {
  // Check if HN and ID card number is unique
  const isUniqueHN = await validateDuplicateHN(customer.hn)
  const isUniqueIDCard = await validateDuplicateIDCard(customer.identification_card_number)

  // Not unique, show error message
  if (typeof isUniqueHN === 'object') {
    displayMessage.value.message = t('error.hnIsAlreadyUsed')

    // On existing ID card
  } else if (typeof isUniqueIDCard === 'object') {
    console.error(isUniqueIDCard)
    displayMessage.value.message = t('error.identificationCardNumberIsAlreadyUsed')

    // Otherwise, go to create parent profile
  } else {
    storeCustomerProfile()
    // Clear dirty state
    clearDirty()
    router.push({ name: 'registerNewParent', query: { ...route.query } })
    return
  }
  displayMessage.value.isShown = true
  scrollToTop()
}

async function confirmSubmit() {
  try {
    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // Request to create new customer
    const result = await axios.post('/api/customer_account/info', customer, getCSRFConfig())
    handleSuccessfulLeave(result.data.id)
  } catch (error) {
    displayMessage.value.severity = 'error'
    console.error(error)
    if (error instanceof ValidationError) {
      validationError.value = error
      scrollToTop()
      displayMessage.value.message = t('error.invalidCustomerProfile')
    } else if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    } else {
      displayMessage.value.message = t('error.unknown')
    }
    displayMessage.value.isShown = true
  } finally {
    setLoading(false)
  }
}

// Clear validation error after selecting existing customer
watch(
  () => existingSelected.value,
  () => (validationError.value = undefined)
)

// ----------------------------------------------------------------------

// Store Edited Customer Profile ----------------------------------------

import { storedCustomer, storedKitRegistration } from '@/stores/kitRegistration'

function storeCustomerProfile() {
  Object.assign(storedCustomer.value, customer)
}

// Initialize form data from persisted data
onBeforeMount(async () => {
  if (storedKitRegistration.value.customer.identification_card_number) existingChecked.value = true
  Object.assign(customer, JSON.parse(JSON.stringify(storedCustomer.value)))
})

// ----------------------------------------------------------------------
</script>
