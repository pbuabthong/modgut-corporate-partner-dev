<template>
  <div>
    <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
      {{ displayMessage.message }}
    </Message>
    <CustomerDetail editable v-model:data="customer" :validationError="validationError" />
    <HealthDetail editable v-model:data="customer" :validationError="validationError" />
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
        rounded
        class="c-btn-pri"
      />
    </div>
  </div>
</template>
<script lang="ts" setup>
import { reactive, ref } from 'vue'

import Message from 'primevue/message'
import Button from '@/components/Button.vue'
import CustomerDetail from '@/views/customer-info/components/CustomerDetail.vue'
import HealthDetail from '@/views/customer-info/components/HealthDetail.vue'

import { CUSTOMER_PROFILE_FORM_INITIATE_STATE, INITIAL_DISPLAY_STATE } from '@/assets/default'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

import { ICustomerProfile } from '@/types/data'
const customer = reactive<ICustomerProfile>(
  JSON.parse(JSON.stringify(CUSTOMER_PROFILE_FORM_INITIATE_STATE))
)

// Submit Form
import { ValidationError } from 'joi'
import { validateCustomer } from '../customer-info/validators/customer'
import { scrollToTop } from '@/utils/screen'
const validationError = ref<ValidationError>()
const displayMessage = reactive({ ...INITIAL_DISPLAY_STATE })
function submit() {
  validationError.value = undefined
  try {
    const validation = validateCustomer(customer)
    if (validation.error) throw validation.error
    router.push({ name: 'consentMethods' })
  } catch (error) {
    displayMessage.severity = 'error'
    if (error instanceof ValidationError) {
      validationError.value = error
      scrollToTop()
      displayMessage.message = t('error.invalidCustomerProfile')
    } else {
      // TODO: Handle other errors
    }
    displayMessage.isShown = true
  }
}
</script>
