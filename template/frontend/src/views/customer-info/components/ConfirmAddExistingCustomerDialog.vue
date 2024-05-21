<template>
  <Dialog v-model:visible="visible" type="warn" noLabel="common.cancel" yesLabel="common.confirm">
    <div class="tw-text-center">
      <div class="tw-text-lg tw-font-medium">
        {{ t('instruction.confirmAddExistingCustomer.title') }}
      </div>
      <Message
        v-if="displayMessage.isShown"
        :severity="displayMessage.severity"
        :closable="false"
        class="tw-text-left"
      >
        {{ displayMessage.message }}
      </Message>
      <div class="tw-flex tw-items-center">
        <label class="tw-mr-2 tw-mb-0 tw-mt-2 tw-w-24">{{ t('title.customerName') }}</label>
        <InputBox
          id="fullname"
          disabled
          readOnly
          :modelValue="props.selected.fullname"
          type="text"
          class="tw-w-full tw-my-0"
        />
      </div>
      <div class="tw-flex tw-items-center">
        <label class="tw-mr-2 tw-pr-2 tw-mb-0 tw-mt-2 tw-w-24 tw-justify-end tw-flex">
          <div>HN</div>
          <span class="tw-text-red-500">*</span>
        </label>
        <InputBox id="hn" type="text" class="tw-w-full tw-my-0" v-model="hnValue" />
      </div>
      <div class="tw-my-3">{{ t('instruction.confirmAddExistingCustomer.subtitle') }}</div>
      <div class="tw-bg-slate-100 tw-mx-auto tw-rounded-lg tw-py-3 tw-font-medium">
        {{ affiliate.name_en }}
        <span v-if="affiliate.name_th">({{ affiliate.name_th }})</span>
      </div>
    </div>
    <template #action>
      <div class="tw-flex tw-items-center tw-justify-center tw-gap-2 tw-mt-6">
        <Button
          @click="visible = false"
          :label="t('common.cancel')"
          icon="fa-solid fa-caret-left"
          buttonType="leftSlash"
          rounded
          class="c-btn-slate"
        />
        <Button
          @click="validation"
          :label="t('common.confirm')"
          icon="fa-solid fa-caret-right"
          :isLoading="isLoading"
          :disabled="isLoading || !hnValue"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </div>
    </template>
  </Dialog>
</template>

<script lang="ts" setup>
import { ref, PropType, computed } from 'vue'
import axios, { AxiosError } from 'axios'

import Dialog from '@/components/Dialog.vue'
import InputBox from '@/components/InputBox.vue'
import Message from 'primevue/message'

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const visible = ref(false)
defineExpose({ visible })
const emit = defineEmits(['toHandleLeaveForExistCustomer'])

interface IExistingCustomerDT {
  id: number
  identification_card_number: string
  fullname: string
  is_partner_customer: boolean
  is_affiliate_customer: boolean
}

const props = defineProps({
  selected: {
    type: Object as PropType<IExistingCustomerDT>,
    required: true,
  },
})

// get affiliate
import { accountAuthStore } from '@/stores/auth'
const affiliate = computed(() => accountAuthStore.affiliate)

// Existing Customer
import { useCustomer } from '@/composables/customer'
const { getCustomerInfo } = useCustomer()

// Validate
const hnValue = ref()

import { ValidationError } from 'joi'
import { validateCustomer } from '@/views/customer-info/validators/customer'
import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()
const validationError = ref<ValidationError>()

import { getCSRFConfig } from '@/utils/auth'
import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import {
  registrationStore,
  storeRegistrationPersist,
} from '@/stores/kit'

async function validation() {
  validationError.value = undefined
  try {
    displayMessage.value.isShown = false

    // validate schema
    const customer = await getCustomerInfo(props.selected.id)
    customer.hn = hnValue.value
    const validation = validateCustomer(customer)
    if (validation.error) throw validation.error

    // store hn that fill from user and existing customer to use on consent page
    Object.assign(registrationStore.customer, customer)
    storeRegistrationPersist()

    // await axios.post('/api/customer_account/info', customer, getCSRFConfig())

    // emit to function HandleLeaveForExistCustomer in RegisterNew.vue to clearDirty and routing to req consent page
    emit('toHandleLeaveForExistCustomer', props.selected)
  } catch (error) {
    displayMessage.value.severity = 'error'
    console.error(error)

    if (error instanceof ValidationError) {
      validationError.value = error
      displayMessage.value.message = t('error.invalidCustomerProfile')
    } else {
      displayMessage.value.message = t('error.unknown')
    }

    displayMessage.value.isShown = true
  }
}

// async function validation() {
//   validationError.value = undefined
//   try {
//     // Prevent multiple submission
//     if (isLoading.value) return
//     setLoading(true)

//     displayMessage.value.isShown = false

//     const customer = await getCustomerInfo(props.selected.id)
//     customer.hn = hnValue.value

//     const validation = validateCustomer(customer)
//     if (validation.error) throw validation.error

//     await axios.post('/api/customer_account/info', customer, getCSRFConfig())
//     emit('toHandleLeaveForExistCustomer', props.selected)
//   } catch (error) {
//     displayMessage.value.severity = 'error'
//     console.error(error)

//     if (error instanceof ValidationError) {
//       validationError.value = error
//       displayMessage.value.message = t('error.invalidCustomerProfile')
//     } else if (error instanceof AxiosError) {
//       const e = getResponseErrorMessage(error)
//       displayMessage.value.message = e.message
//     } else {
//       displayMessage.value.message = t('error.unknown')
//     }
//     displayMessage.value.isShown = true
//   } finally {
//     setLoading(false)
//   }
// }
</script>
