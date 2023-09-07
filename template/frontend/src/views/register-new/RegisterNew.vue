<template>
  <div>
    <CustomerDetail editable :data="customer" :validationError="validationError" />
    <HealthDetail editable />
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

import Button from '@/components/Button.vue'
import CustomerDetail from '@/views/customer-info/components/CustomerDetail.vue'
import HealthDetail from '@/views/customer-info/components/HealthDetail.vue'

import { CUSTOMER_PROFILE_FORM_INITIATE_STATE } from '@/assets/default'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

import { ICustomerProfile } from '@/types/data'
const customer = reactive<ICustomerProfile>(CUSTOMER_PROFILE_FORM_INITIATE_STATE)

// Validate Fields

// Submit Form
import { ValidationError } from 'joi'
import { validateCustomer } from '../customer-info/validators/customer'
const validationError = ref<ValidationError>()
function submit() {
  validationError.value = undefined
  try {
    const validation = validateCustomer(customer)
    if (validation.error) throw validation.error
    // router.push({ name: 'consentChannels' })
  } catch (error) {
    if (error instanceof ValidationError) {
      validationError.value = error
    } else {
    }
  }
}
</script>
