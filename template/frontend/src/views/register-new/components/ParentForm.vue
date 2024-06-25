<template>
  <div class="tw-flex tw-justify-end tw-my-6">
    <CurrentRegistrationInfo />
  </div>
  <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
    {{ displayMessage.message }}
  </Message>
  <CustomerDetail
    :data="parent"
    @update:data="handleCustomerUpdate"
    @checkExisting="existingChecked = true"
    @selectExisting="existingSelected = true"
    :validationError="validationError"
    editable
    profileType="parent"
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
    :customer="registrationStore.customer"
    :parent="parent"
    :affiliate="affiliate"
    @confirm="confirmSubmit"
  />
</template>

<script lang="ts" setup>
import { IAffiliate, ICustomerProfile } from '@/types/data'
import CustomerDetail from '@/views/customer-info/components/CustomerDetail.vue'
import CurrentRegistrationInfo from '@/views/register/components/CurrentRegistrationInfo.vue'
import Message from 'primevue/message'
import ConfirmDialog from './ConfirmDialog.vue'

import { ValidationError } from 'joi'

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useDirty } from '@/composables/dirty'
const { setDirty, clearDirty } = useDirty()

const emit = defineEmits(['error'])

// Customer -------------------------------------------------------------

import { onMounted, reactive, ref, watch } from 'vue'
import { AFFILIATE_FORM_INIT_STATE, CUSTOMER_PROFILE_FORM_INIT_STATE } from '@/defaults'

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

const parent = reactive<ICustomerProfile>(
  JSON.parse(JSON.stringify(CUSTOMER_PROFILE_FORM_INIT_STATE))
)

watch(parent, () => setDirty())

// Handle customer information update
function handleCustomerUpdate(update: ICustomerProfile) {
  Object.assign(parent, update)
}

// ----------------------------------------------------------------------

// Submit Form ----------------------------------------------------------
import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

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
    const validation = validateCustomer(parent, 'parent')
    if (validation.error) throw validation.error
    else if (
      parent.identification_card_number == registrationStore.customer.identification_card_number
    ) {
      displayMessage.value.message = t('error.duplicateIDWithMinor')
      displayMessage.value.isShown = true
      return
    }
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
    clearDirty()
    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)
    // Request to create new customer
    const parent_result = await axios.post('/api/customer_account/info', parent, getCSRFConfig()) 
    registrationStore.customer.parent_id = parent_result.data.id
    registrationStore.customer.relation = parent.relation

    // Must not have query cid from parentTypes
    if (!route.query.cid) {
      const minor_result = await axios.post(
        '/api/customer_account/info',
        registrationStore.customer,
        getCSRFConfig()
      )

      // create parental_history
      const body = {
        cid: minor_result.data.id,
        pid: parent_result.data.id,
        relation: registrationStore.customer.relation,
      }
      await axios.post('/api/customer_account/parent', body, getCSRFConfig())
      handleSuccessfulLeave(minor_result.data.id)
    }
    else {
      const body = {
        cid: route.query.cid,
        pid: parent_result.data.id,
        relation: registrationStore.customer.relation,
      }
      await axios.post('/api/customer_account/parent', body, getCSRFConfig())
      handleSuccessfulLeave(route.query.cid)
    }
  } catch (error) {
    displayMessage.value.severity = 'error'
    console.error(error)
    if (error instanceof ValidationError) {
      validationError.value = error
      scrollToTop()
      displayMessage.value.message = t('error.invalidCustomerProfile')

      // if parent account had created
      if (!!registrationStore.customer.parent_id) {
        emit('error', t('error.invalidCustomerProfile'))
        handleGoBack()
      }
    } else if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message

      // if parent account had created
      if (!!registrationStore.customer.parent_id) {
        emit('error', e.message)
        handleGoBack()
      }
    } else {
      displayMessage.value.message = t('error.unknown')
    }
    displayMessage.value.isShown = true
  } finally {
    setLoading(false)
  }
}

// Clear validation error after selecting existing parent
watch(
  () => existingSelected.value,
  () => (validationError.value = undefined)
)

// Affiliate Info -------------------------------------------------------

import { accountAuthStore } from '@/stores/auth'
import { getCSRFConfig } from '@/utils/auth'
import axios, { AxiosError } from 'axios'

const affiliate = ref<IAffiliate>({ ...AFFILIATE_FORM_INIT_STATE })

// Get affiliate information from current user
async function initCurrentAffiliate() {
  if (!accountAuthStore.affiliate) return
  affiliate.value = accountAuthStore.affiliate
}
initCurrentAffiliate()

// ----------------------------------------------------------------------

async function handleSuccessfulLeave(cid: any) {
  clearDirty()
  setLoading(true)
  // Store the customer information
  // TODO: refreshCustomerStore(cid)
  // await refreshCustomerStore(cid)
  router.push({
    name: 'consentTypes',
    query: {
      ...route.query,
      cid,
    },
  })
  setLoading(false)
}

// Store edited parent profile
import { registrationStore, storeRegistrationPersist, restoreRegistrationStore } from '@/stores/kit'

function storeParentProfile() {
  Object.assign(registrationStore.parent, parent)
  storeRegistrationPersist()
}

// Initialize form data from persisted data
onMounted(() => {
  if (registrationStore.parent.identification_card_number) existingChecked.value = true
  restoreRegistrationStore()
  Object.assign(parent, JSON.parse(JSON.stringify(registrationStore.parent)))
})

function handleGoBack() {
  clearDirty()
  storeParentProfile()
  router.go(-1)
}
</script>
