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
      :validationError="validationError"
      editable
      @toHandleSuccessfulLeaveForExistCustomer="handleSuccessfulLeaveForExistingCustomer"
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
        :label="t('common.save')"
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
import { reactive, ref, watch } from 'vue'

import Message from 'primevue/message'
import Button from '@/components/Button.vue'
import CustomerDetail from '@/views/customer-info/components/CustomerDetail.vue'
import HealthDetail from '@/views/customer-info/components/HealthDetail.vue'
import CurrentRegistrationInfo from '@/views/register/components/CurrentRegistrationInfo.vue'
import AffiliateCustomerForm from './components/AffiliateCustomerForm.vue'
import ConfirmDialog from './components/ConfirmDialog.vue'

import { AFFILIATE_FORM_INIT_STATE, CUSTOMER_PROFILE_FORM_INIT_STATE } from '@/assets/default'
import { IAffiliate, ICustomerProfile } from '@/types/data'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

// Customer -------------------------------------------------------------

const customer = reactive<ICustomerProfile>(
  JSON.parse(JSON.stringify(CUSTOMER_PROFILE_FORM_INIT_STATE))
)

// Handle customer information update
function handleCustomerUpdate(update: ICustomerProfile) {
  Object.assign(customer, update)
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

async function handleSuccessfulLeave(cid: number) {
  clearDirty()
  // Store the customer information
  await refreshCustomerStore(cid)
  router.push({ name: 'consentTypes', query: { cid, ...route.query } })
}

// For Clear Dirty Before Post Affiliate Exisiting Customer

const customerSelected = ref()
const isCustomerSelectedActiveConsent = ref()

interface IExistingCustomerDT {
  id: number
  identification_card_number: string
  fullname: string
  is_partner_customer: boolean
  is_affiliate_customer: boolean
}

async function handleSuccessfulLeaveForExistingCustomer(selected: IExistingCustomerDT) {
  customerSelected.value = selected

  clearDirty()
  await refreshCustomerStore(customerSelected.value.id)
  await getActiveConsent(customerSelected.value.id)

  if (customerSelected.value.is_partner_customer && !customerSelected.value.is_affiliate_customer) {
    // เข้าหน้าผูกหลอด
    return router.push({ name: 'registerKit', query: { cid: selected.id, ...route.query } })
  } else if (!customerSelected.value.is_partner_customer && isCustomerSelectedActiveConsent.value) {
    // เข้าหน้าขอ permission
    router.push({ name: 'consentTypes', query: { cid: selected.id, reqP: '1', reqC: '0' } })
  } else if (
    !customerSelected.value.is_partner_customer &&
    !isCustomerSelectedActiveConsent.value
  ) {
    // เข้าหน้าขอ permission + ขอ consent
    router.push({ name: 'consentTypes', query: { cid: selected.id, reqP: '1', reqC: '1' } })
  }
}

// ----------------------------------------------------------------------

// Consent --------------------------------------------------------------

async function getActiveConsent(user_id: number) {
  try {
    const params = { user_id: user_id }
    const result = await axios.get('/api/consent/is_active', { params })
    isCustomerSelectedActiveConsent.value = result.data.is_active
  } catch (error) {
    console.error(`Error getting active consent: ${error}`)
  }
}

// Submit Form ----------------------------------------------------------

import axios, { AxiosError } from 'axios'
import { ValidationError } from 'joi'
import { getCSRFConfig } from '@/utils/auth'
import { validateCustomer } from '@/views/customer-info/validators/customer'
import { scrollToTop } from '@/utils/screen'

const validationError = ref<ValidationError>()
const existingChecked = ref(false)

const confirmDialog = ref()

async function submit() {
  if (!existingChecked.value) return
  validationError.value = undefined
  try {
    displayMessage.value.isShown = false
    const validation = validateCustomer(customer)
    if (validation.error) throw validation.error
    confirmDialog.value.visible = true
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

// ----------------------------------------------------------------------
</script>
