<template>
  <div>
    <div class="tw-flex tw-justify-end tw-my-6">
      <CurrentRegistrationInfo />
    </div>
    <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
      {{ displayMessage.message }}
    </Message>
    <AffiliateCustomerForm
      :data="customer"
      :affiliate="affiliate"
      :validationError="validationError"
      @update:data="handleCustomerUpdate"
    />
    <CustomerDetail
      :data="customer"
      @update:data="handleCustomerUpdate"
      @checkExisting="existingChecked = true"
      @selectExisting="existingSelected = true"
      @inputBlur="handleBlurInputBox"
      :validationError="validationError"
      editable
      @toHandleLeaveForExistCustomer="handleLeaveForExistingCustomer"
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
import { onMounted, reactive, ref, watch } from 'vue'
import axios, { AxiosError } from 'axios'
import { ValidationError } from 'joi'

import Message from 'primevue/message'
import Button from '@/components/Button.vue'
import CustomerDetail from '@/views/customer-info/components/CustomerDetail.vue'
import HealthDetail from '@/views/customer-info/components/HealthDetail.vue'
import CurrentRegistrationInfo from '@/views/register/components/CurrentRegistrationInfo.vue'
import AffiliateCustomerForm from './AffiliateCustomerForm.vue'
import ConfirmDialog from './ConfirmDialog.vue'

import { AFFILIATE_FORM_INIT_STATE, CUSTOMER_PROFILE_FORM_INIT_STATE } from '@/defaults'
import { IAffiliate, ICustomerProfile } from '@/types/data'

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

const props = defineProps({
  errorMessage: { type: String, default: undefined },
})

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
} from '@/views/customer-info/validators/customer'

const customer = reactive<ICustomerProfile>(
  JSON.parse(JSON.stringify(CUSTOMER_PROFILE_FORM_INIT_STATE))
)

// Handle customer information update
function handleCustomerUpdate(update: ICustomerProfile) {
  Object.assign(customer, update)
}

// Handle input box blur event
async function handleBlurInputBox(key: string) {
  switch (key) {
    case 'identification_card_number':
      const result = await validateDuplicateIDCard(customer.identification_card_number)
      if (typeof result === 'object') {
        console.error(result)
        const ve = convertToValidationError(result, key)
        validationError.value = ve
      }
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

import { refreshCustomerStore } from '@/stores/customer'

watch(customer, () => setDirty())

// only for new customer
async function handleSuccessfulLeave(cid: number) {
  clearDirty()
  // Store the customer information
  await refreshCustomerStore(cid)
  router.push({
    name: 'consentTypes',
    query: {
      cid,
      isPermitted: 1,
      ...route.query,
    },
  })
}

interface IExistingCustomer {
  customer: {
    id: number
    hn: string
    is_partner_customer: boolean
    is_affiliate_customer: boolean
  }
  customer_permission: {
    data: {
      is_active: boolean
      is_permitted: boolean
    }
  }
}

async function handleLeaveForExistingCustomer(existingCustomer: IExistingCustomer) {
  clearDirty()

  if (existingCustomer.customer.is_partner_customer) {
    // เข้าหน้าผูกหลอด
    return router.push({
      name: 'registerKit',
      query: { cid: existingCustomer.customer.id, ...route.query },
    })
  } else if (!existingCustomer.customer.is_partner_customer) {
    // เข้าหน้าขอ permission
    router.push({
      name: 'consentTypes',
      query: {
        cid: existingCustomer.customer.id,
        hn: existingCustomer.customer.hn,
        isExistingCustomer: 1,
        isActive: existingCustomer.customer_permission.data.is_active ? 1 : undefined,
        isPermitted: existingCustomer.customer_permission.data.is_permitted ? 1 : undefined,
      },
    })
  }
}

// ----------------------------------------------------------------------

// Submit Form ----------------------------------------------------------

import { getCSRFConfig } from '@/utils/auth'
import { validateCustomer } from '@/views/customer-info/validators/customer'
import { scrollToTop } from '@/utils/screen'

const validationError = ref<ValidationError>()
const existingChecked = ref(false)
const existingSelected = ref(false)

const confirmDialog = ref()

async function submit() {
  if (!existingChecked.value) return
  validationError.value = undefined
  try {
    displayMessage.value.isShown = false
    const validation = validateCustomer(
      customer,
      route.name == 'registerNewMinor' ? 'minor' : 'adult'
    )
    if (validation.error) throw validation.error
    else if (route.name == 'registerNewMinor') goCreateParentProfile()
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

// if register minor profile
async function goCreateParentProfile() {
  clearDirty()
  const isUniqueHN = await validateDuplicateHN(customer.hn)
  const isUniqueIDCard = await validateDuplicateIDCard(customer.identification_card_number)
  if (!isUniqueHN) {
    displayMessage.value.message = t('error.hnIsAlreadyUsed')
  } else if (typeof isUniqueIDCard === 'object') {
    console.error(isUniqueIDCard)
    displayMessage.value.message = t('error.identificationCardNumberIsAlreadyUsed')
  } else {
    storeCustomerProfile()
    router.push({
      name: 'registerNewParent',
      query: {
        ...route.query,
      },
    })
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

// Store edited customer profile
import { registrationStore, storeRegistrationPersist, restoreRegistrationStore } from '@/stores/kit'

function storeCustomerProfile() {
  Object.assign(registrationStore.customer, customer)
  storeRegistrationPersist()
}

// Initialize form data from persisted data
onMounted(() => {
  if (registrationStore.customer.identification_card_number) existingChecked.value = true
  restoreRegistrationStore()
  Object.assign(customer, JSON.parse(JSON.stringify(registrationStore.customer)))
})
</script>
