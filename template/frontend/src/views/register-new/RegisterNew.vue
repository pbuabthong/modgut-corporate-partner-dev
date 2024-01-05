<template>
  <div>
    <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
      {{ displayMessage.message }}
    </Message>
    <AffiliateCustomerForm :data="customer" @update:data="handleCustomerUpdate" :validationError="validationError" />
    <CustomerDetail
      :data="customer"
      @update:data="handleCustomerUpdate"
      @checkExisting="existingChecked = true"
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
        @click="router.push({ name: 'register' })"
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
        :disabled="!existingChecked"
        rounded
        class="c-btn-pri"
      />
    </div>
  </div>
</template>
<script lang="ts" setup>
import { reactive, ref, watch } from 'vue'

import Message from 'primevue/message'
import Button from '@/components/Button.vue'
import CustomerDetail from '@/views/customer-info/components/CustomerDetail.vue'
import HealthDetail from '@/views/customer-info/components/HealthDetail.vue'
import AffiliateCustomerForm from './components/AffiliateCustomerForm.vue'

import { CUSTOMER_PROFILE_FORM_INIT_STATE, INITIAL_DISPLAY_STATE } from '@/assets/default'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

// Customer -------------------------------------------------------------

import { ICustomerProfile } from '@/types/data'
const customer = reactive<ICustomerProfile>(
  JSON.parse(JSON.stringify(CUSTOMER_PROFILE_FORM_INIT_STATE))
)

// Handle customer information update
function handleCustomerUpdate(update: ICustomerProfile) {
  Object.assign(customer, update)
}

// ----------------------------------------------------------------------

// Unsaved changes ------------------------------------------------------

import { useDirty } from '@/composables/dirty'
const { setDirty, clearDirty } = useDirty()

watch(customer, () => setDirty())

function handleSuccessfulLeave(cid: number) {
  clearDirty()
  router.push({ name: 'consentTypes', query: { cid } })
}

// ----------------------------------------------------------------------

// Submit Form ----------------------------------------------------------

import axios, { AxiosError } from 'axios'
import { ValidationError } from 'joi'
import { getCSRFConfig } from '@/utils/auth'
import { validateCustomer } from '@/views/customer-info/validators/customer'
import { scrollToTop } from '@/utils/screen'
import { getResponseErrorMessage } from '@/utils/error'

const validationError = ref<ValidationError>()
const displayMessage = reactive({ ...INITIAL_DISPLAY_STATE })
const existingChecked = ref(false)

async function submit() {
  if (!existingChecked.value) return
  validationError.value = undefined
  try {
    const validation = validateCustomer(customer)
    if (validation.error) throw validation.error
    displayMessage.isShown = false
    // Request to create new customer
    const result = await axios.post('/api/customer_account/info', customer, getCSRFConfig())
    handleSuccessfulLeave(result.data.id)
  } catch (error) {
    displayMessage.severity = 'error'
    console.error(error)
    if (error instanceof ValidationError) {
      validationError.value = error
      scrollToTop()
      displayMessage.message = t('error.invalidCustomerProfile')
    } else if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.message = e.isI18n ? t(e.message) : e.message
    } else {
      // TODO: Handle other errors
    }
    displayMessage.isShown = true
  }
}

// ----------------------------------------------------------------------
</script>
