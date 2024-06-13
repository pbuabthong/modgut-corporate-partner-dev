<template>
  <div class="tw-pb-6">
    <Message
      v-if="!isEditable"
      :severity="thirdPartyDisplayMessage.severity"
      :closable="false"
      class="tw-mt-0"
    >
      {{ thirdPartyDisplayMessage.message }}
    </Message>
    <Message
      v-if="displayMessage.isShown"
      :severity="displayMessage.severity"
      :closable="false"
      :class="{ 'tw-mt-0': isEditable }"
    >
      {{ displayMessage.message }}
    </Message>
    <AffiliateCustomerForm
      :data="customer"
      :affiliate="affiliate"
      :validationError="validationError"
      @update:data="handleCustomerUpdate"
      :editable="isEditable"
    />
    <CustomerDetail
      :data="customer"
      @update:data="handleCustomerUpdate"
      :validationError="validationError"
      :editable="isEditable"
      isEdit
    />
    <HealthDetail
      :data="customer"
      @update:data="handleCustomerUpdate"
      :validationError="validationError"
      :editable="isEditable"
    />
    <div class="tw-flex tw-justify-between tw-items-center">
      <Button
        @click="handleLeave"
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
        rounded
        class="c-btn-pri"
        :disabled="!isDirty"
      />
    </div>
    <InformSelfEditDialog ref="informSelfEditDialog" :visible="!isEditable" @close="handleCancel" />
    <ConfirmDialog
      ref="confirmDialog"
      :customer="customer"
      :affiliate="affiliate"
      @confirm="confirmSubmit"
    />
    <CompleteDialog
      ref="completeDialog"
      :isConsentRequired="isConsentRequired"
      @next="handleSuccessfulLeave"
    />
  </div>
</template>
<script lang="ts" setup>
import { computed, ref, watch } from 'vue'

import AffiliateCustomerForm from '../register-new/components/AffiliateCustomerForm.vue'
import CustomerDetail from '../customer-info/components/CustomerDetail.vue'
import HealthDetail from '../customer-info/components/HealthDetail.vue'
import InformSelfEditDialog from './components/InformSelfEditDialog.vue'
import ConfirmDialog from './components/ConfirmDialog.vue'
import CompleteDialog from './components/CompleteDialog.vue'

import Message from 'primevue/message'

import { IAffiliate, ICustomerProfile } from '@/types/data'
import { AFFILIATE_FORM_INIT_STATE, CUSTOMER_PROFILE_FORM_INIT_STATE } from '@/defaults'

import { useRoute, useRouter } from 'vue-router'
const route = useRoute()
const router = useRouter()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

// Editable -------------------------------------------------------

const { displayMessage: thirdPartyDisplayMessage } = useDisplayMessage({
  severity: 'warn',
  message: t('instruction.notAllowThirdPartyToEditCustomerData'),
  isShown: false,
})

const informSelfEditDialog = ref()

const isEditable = computed(() => customer.value.allow_edit_by_third_party)

// ----------------------------------------------------------------

// Customer Data --------------------------------------------------

import { useCustomer } from '@/composables/customer'
const { getCustomerInfo } = useCustomer()

const customer = ref<ICustomerProfile>(JSON.parse(JSON.stringify(CUSTOMER_PROFILE_FORM_INIT_STATE)))
const customerBeforeChange = ref<ICustomerProfile>(
  JSON.parse(JSON.stringify(CUSTOMER_PROFILE_FORM_INIT_STATE))
)

// Handle customer information update
function handleCustomerUpdate(update: ICustomerProfile) {
  Object.assign(customer, update)
  if (isFirstChange.value) isFirstChange.value = false
  else setDirty()
}

// Get customer information from API
async function initCustomerInfo() {
  const cid = parseInt(route.params.id as string)
  customer.value = await getCustomerInfo(cid)
  customerBeforeChange.value = customer.value
}
initCustomerInfo()

// ----------------------------------------------------------------

// Affiliate Info -------------------------------------------------

import { accountAuthStore } from '@/stores/auth'

const affiliate = ref<IAffiliate>({ ...AFFILIATE_FORM_INIT_STATE })

// Get affiliate information from current user
async function initCurrentAffiliate() {
  if (!accountAuthStore.affiliate) return
  affiliate.value = accountAuthStore.affiliate
}
initCurrentAffiliate()

// ----------------------------------------------------------------

// Unsaved changes or nothing changes -----------------------------

import { useDirty } from '@/composables/dirty'
const { setDirty, clearDirty, isDirty } = useDirty()

const isFirstChange = ref(true)

watch(customer, () => {
  if (!isFirstChange.value) setDirty()
})

function handleCancel() {
  clearDirty()
  router.go(-1)
}

function handleLeave() {
  if (route.name === 'editCustomerInfo') return router.go(-1)
  return router.push({ name: 'register' })
}

function handleSuccessfulLeave() {
  clearDirty()
  if (!isConsentRequired.value) return router.go(-1)
  router.push({ name: 'consentTypes', query: { cid: route.params.id } })
}

// ----------------------------------------------------------------

// Submit ---------------------------------------------------------

import axios, { AxiosError } from 'axios'
import { ValidationError } from 'joi'
import { getCSRFConfig } from '@/utils/auth'
import { validateCustomer } from '@/views/customer-info/validators/customer'
import { scrollToTop } from '@/utils/screen'

const validationError = ref<ValidationError>()

const confirmDialog = ref()
const completeDialog = ref()

const isConsentRequired = ref(false)

async function submit() {
  validationError.value = undefined
  try {
    displayMessage.value.isShown = false
    const validation = validateCustomer(customer.value, customer.value.parent_id?'minor':'adult')
    if (validation.error) throw validation.error
    confirmDialog.value.visible = true
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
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
    const result = await axios.put('/api/customer_account/info', customer.value, getCSRFConfig())
    isConsentRequired.value = result.data.key === 'noActiveConsent'
    completeDialog.value.visible = true
  } catch (error) {
    displayMessage.value.severity = 'error'
    console.error(error)
    if (error instanceof ValidationError) {
      validationError.value = error
      displayMessage.value.message = t('error.invalidCustomerProfile')
    } else if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    } else {
      displayMessage.value.message = t('error.unknown')
    }
    displayMessage.value.isShown = true
    scrollToTop()
  } finally {
    setLoading(false)
  }
}

// ----------------------------------------------------------------
</script>
