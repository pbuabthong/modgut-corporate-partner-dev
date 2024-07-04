<template>
  <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
    {{ displayMessage.message }}
  </Message>
  <CustomerDetail
    :data="parent"
    @update:data="handleCustomerUpdate"
    @checkExisting="existingChecked = true"
    @selectExisting="existingSelected = true"
    @inputBlur="handleBlurInputBox"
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
    :customer="storedCustomer"
    :parent="parent"
    :affiliate="affiliate"
    @confirm="confirmSubmit"
  />
</template>

<script lang="ts" setup>
import { onBeforeMount, reactive, ref, watch } from 'vue'
import { ValidationError } from 'joi'

import { IAffiliate, ICustomerProfile, IParentProfile } from '@/types/data'
import CustomerDetail from '@/views/customer-info/components/CustomerDetail.vue'
import Message from 'primevue/message'
import ConfirmDialog from './ConfirmDialog.vue'

import { validateDuplicateIDCard, validateParent } from '@/views/customer-info/validators/customer'
import { AFFILIATE_FORM_INIT_STATE, PARENT_PROFILE_FORM_INIT_STATE } from '@/defaults'
import { generateTemporaryIDNumber } from '@/utils/form'
import { scrollToTop } from '@/utils/screen'

const emit = defineEmits(['error'])

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useDirty } from '@/composables/dirty'
const { setDirty, clearDirty } = useDirty()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

import { useError } from '@/composables/error'
const { getResponseErrorMessage, convertToValidationError } = useError()

// Customer -------------------------------------------------------------

import { useCustomer } from '@/composables/customer'
const { convertCustomerToParentProfile, convertParentToCustomerProfile } = useCustomer()

const parent = reactive<IParentProfile>(JSON.parse(JSON.stringify(PARENT_PROFILE_FORM_INIT_STATE)))

// Handle customer information update
function handleCustomerUpdate(update: ICustomerProfile) {
  // Convert from ICustomerProfile to IParentProfile
  const updatedParent = convertCustomerToParentProfile(update)
  Object.assign(parent, updatedParent)
  clearDirty()
}

// Set dirty state when customer information is updated
watch(parent, () => setDirty())

// ----------------------------------------------------------------------

// Submit Form ----------------------------------------------------------

const validationError = ref<ValidationError>()
const existingChecked = ref(false)
const existingSelected = ref(false)

const confirmDialog = ref()

// Handle input box blur event
async function handleBlurInputBox(key: string) {
  switch (key) {
    case 'identification_card_number':
      const result = await validateDuplicateIDCard(parent.identification_card_number)
      if (typeof result === 'object') {
        console.error(result)
        const ve = convertToValidationError(result, key)
        validationError.value = ve
      }
  }
}

async function submit() {
  try {
    // If existing customer is not checked, do nothing
    if (!existingChecked.value) return

    // Clear previous validation error and message
    validationError.value = undefined
    displayMessage.value.isShown = false

    // Auto generate temporary ID number for parent
    parent.id = generateTemporaryIDNumber()

    // Validate customer information
    const validation = validateParent(parent, storedCustomer.value.pref_lang)
    if (validation.error) throw validation.error

    // Check minor and parent ID card duplication
    if (parent.identification_card_number === storedCustomer.value.identification_card_number) {
      displayMessage.value.message = t('error.duplicateIDWithMinor')
      displayMessage.value.isShown = true
      return
    }

    // Show confirm dialog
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
    // Clear dirty state
    clearDirty()

    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // Convert parent back to customer profile
    const parentAsCustomerProfile = convertParentToCustomerProfile(parent)

    // Request to create new customer for parent and set the minor <> parent relation
    const parentResult = await axios.post(
      '/api/customer_account/info',
      { __is_parent_profile: true, ...parentAsCustomerProfile },
      getCSRFConfig()
    )
    storedCustomer.value.parent_id = parentResult.data.id
    storedCustomer.value.relation = parent.relation

    // For parent registration (No query parameter: cid), also create minor account
    if (!route.query.cid) {
      const minorResult = await axios.post(
        '/api/customer_account/info',
        storedCustomer.value,
        getCSRFConfig()
      )

      // Create parental_history
      const body = {
        cid: minorResult.data.id,
        pid: parentResult.data.id,
        relation: storedCustomer.value.relation,
      }
      await axios.post('/api/customer_account/parent', body, getCSRFConfig())
      return handleSuccessfulLeave(minorResult.data.id)
    }

    // Otherwise, update the existing parent account with the new minor <> parent relation
    const cid = parseInt(route.query.cid as string)
    const body = {
      cid: cid,
      pid: storedCustomer.value.parent_id,
      relation: storedCustomer.value.relation,
    }
    await axios.post('/api/customer_account/parent', body, getCSRFConfig())
    handleSuccessfulLeave(cid)
  } catch (error) {
    displayMessage.value.severity = 'error'
    console.error(error)
    if (error instanceof ValidationError) {
      validationError.value = error
      scrollToTop()
      displayMessage.value.message = t('error.invalidCustomerProfile')

      // If parent account had created, show error message and go back to the previous page
      if (!!storedCustomer.value.parent_id) {
        emit('error', t('error.invalidCustomerProfile'))
        handleGoBack()
      }
    } else if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message

      // If parent account had created, show error message and go back to the previous page
      if (!!storedCustomer.value.parent_id) {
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

import axios, { AxiosError } from 'axios'

import { accountAuthStore } from '@/stores/auth'
import { getCSRFConfig } from '@/utils/auth'

const affiliate = ref<IAffiliate>({ ...AFFILIATE_FORM_INIT_STATE })

// Get affiliate information from current user
async function initCurrentAffiliate() {
  if (!accountAuthStore.affiliate) return
  affiliate.value = accountAuthStore.affiliate
}

initCurrentAffiliate()

// ----------------------------------------------------------------------

async function handleSuccessfulLeave(cid: number) {
  // Update stored parent profile
  updateStoredParent(parent)

  // Go to the next page
  clearDirty()
  router.push({ name: 'consentTypes', query: { ...route.query, cid } })
}

// Store Parent Profile ------------------------------------------

import { storedCustomer, storedParent, updateStoredParent } from '@/stores/kitRegistration'

// Initialize form data from persisted data
onBeforeMount(() => {
  if (storedParent.value?.identification_card_number) existingChecked.value = true
  Object.assign(parent, JSON.parse(JSON.stringify(storedParent.value)))
})

import { useRouteMetadata } from '@/composables/routeMetadata'
const { lastRouteName } = useRouteMetadata()

function handleGoBack() {

  const requiredFields = ['first_name', 'last_name', 'identification_card_number', 'relation', 'title']
  const isParentFilledCompletely = requiredFields.every(field => !!parent[field as keyof IParentProfile])
  if (lastRouteName.value === 'parentTypes') {
    // always set dirty state when go back to parentTypes because it's the page that will always clear form
    setDirty()
  }
  else {
    // registerNewMinor route is the only route that can have 2 cases
    if (isParentFilledCompletely){
      // clear dirty state and update stored parent 
      // (case: new minor, new parent with all required fields filled then click back)
      clearDirty()
      updateStoredParent(parent)
    }
    else{
      // set dirty state 
      // (case: new minor, new parent with some fields filled then click back)
      setDirty()
    }
  }
  router.go(-1)
}

// -----------------------------------------------------------------------
</script>
