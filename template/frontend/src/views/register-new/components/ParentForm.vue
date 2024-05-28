<template>
  <CustomerDetail
    :data="customer"
    @update:data="handleCustomerUpdate"
    @checkExisting="existingChecked = true"
    @selectExisting="existingSelected = true"
    @inputBlur="handleBlurInputBox"
    :validationError="validationError"
    editable
    @toHandleLeaveForExistCustomer="handleLeaveForExistingCustomer"
    customerType="parent"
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
</template>

<script lang="ts" setup>
import { ICustomerProfile } from '@/types/data';
import CustomerDetail from '@/views/customer-info/components/CustomerDetail.vue'

import { ValidationError } from 'joi'
import { useError } from '@/composables/error'
const { convertToValidationError } = useError()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

// Customer -------------------------------------------------------------

import { validateDuplicateIDCard } from '@/views/customer-info/validators/customer'
import { reactive, ref } from 'vue';
import { CUSTOMER_PROFILE_FORM_INIT_STATE } from '@/assets/default';

import { useLoading } from '@/composables/loading'
const { isLoading } = useLoading(false)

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

function handleLeaveForExistingCustomer(){
  
}

// ----------------------------------------------------------------------

// Submit Form ----------------------------------------------------------
const validationError = ref<ValidationError>()
const existingChecked = ref(false)
const existingSelected = ref(false)

function submit(){

}
</script>
