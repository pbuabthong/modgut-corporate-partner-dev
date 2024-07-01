<template>
  <div>
    <iframe
      id="consent"
      :src="consentFile"
      class="tw-w-full tw-aspect-a4 lg:tw-aspect-video tw-hidden md:tw-block"
      v-if="consentFile"
    ></iframe>
    <div class="tw-relative sm:tw-block md:tw-hidden">
      <div
        class="tw-w-full tw-aspect-a4 lg:tw-aspect-video tw-bg-black tw-absolute tw-bg-opacity-50 tw-flex tw-items-center tw-justify-center"
      >
        <Button
          :label="t('title.download')"
          icon="fa-solid fa-download"
          size="large"
          class="c-btn-emerald"
          @click="downloadPDF"
        />
      </div>
      <object :data="consentFile" type="application/pdf" width="100%"></object>
    </div>
    <div class="tw-mt-6">
      <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
        {{ displayMessage.message }}
      </Message>
      <div class="tw-my-6 tw-flex">
        <Checkbox inputId="confirm-sent" v-model="confirmSent" :binary="true" class="tw-mr-2" />
        <label :class="{ 'tw-font-bold': confirmSent }" for="confirm-sent" class="tw-mb-0">
          {{ t('instruction.confirmWithdrawConsentByCustomer') }}
        </label>
      </div>
      <div class="tw-grid sm:tw-grid-cols-2 tw-grid-cols-1 tw-gap-6">
        <InputBox
          id="consent-date"
          :modelValue="preFillConsent.consent_date"
          :label="t('date.withdrawConsent')"
          :disabled="true"
        />
        <InputBox
          id="consent-giver"
          :modelValue="preFillConsent.consent_giver"
          :label="t('title.sign')"
          :disabled="true"
        />
      </div>
      <div class="tw-text-right tw-mt-6">
        <Button
          @click="withdrawConsent"
          :label="t('action.consentWithdraw')"
          icon="fa-solid fa-times"
          size="large"
          class="c-btn-tri-light"
          :disabled="disableAction || !confirmSent"
        />
      </div>
      <!-- Dialiog: Close Success or already have withdraw consent messgage -->
      <Dialog v-model:visible="confirmSecond" type="success" :disabled="!confirmSent">
        <div class="tw-text-center">
          <div class="tw-mb-6">
            {{ responseMessage }}
          </div>
        </div>
        <template #action>
          <div class="tw-flex tw-items-center tw-justify-center tw-gap-2 tw-mt-6">
            <Button
              @click="toggleConfirmSecondDialog"
              :label="t('common.close')"
              icon="fa-solid fa-xmark"
              rounded
              buttonType="leftSlash"
              class="c-btn-slate"
            />
          </div>
        </template>
      </Dialog>
    </div>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'
import axios, { AxiosError } from 'axios'

import Dialog from '../../components/Dialog.vue'
import Message from 'primevue/message'
import Checkbox from 'primevue/checkbox'

import { getCSRFConfig } from '../../utils/auth'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRoute } from 'vue-router'
const route = useRoute()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useName } from '@/composables/name'
const { getFullname } = useName()

// States ------------------------------------

const confirmSecond = ref(false)
const consentFile = ref()
const disableAction = ref(false)
const consent_giver = ref('')

const ws_token = ref('')
const customer_id = ref('')
const staff_id = ref('')
const consent_destination = ref('')
const consent_method = ref('')
const preFillConsent = ref({
  consent_date: new Date().toLocaleDateString('en-GB', {
    day: 'numeric',
    month: 'numeric',
    year: 'numeric',
  }),
  consent_giver: consent_giver,
})

// Decrypt URL -------------------------------
async function decryptURL() {
  try {
    const params = {
      params: {
        uidb64: route.params.uidb64,
        token: route.params.token,
        contact: route.params.contact,
        consent_method: route.params.consent_method,
        staff_id: route.params.staff_id,
        ws_token: route.params.ws_token,
        is_withdraw: true,
      },
    }
    const result = await axios.get(`/api/consent/response`, params)
    const isMinorCustomer = result.data.customer_info.parent_id != undefined
    customer_id.value = result.data.uid
    consent_destination.value = result.data.contact
    consent_method.value = result.data.consent_method
    staff_id.value = result.data.staff_id

    if (isMinorCustomer) {
      consent_giver.value = getFullname(result.data.customer_info.parent_profile)
    }
    else {
      consent_giver.value = getFullname(result.data.customer_info)
    }

    ws_token.value = result.data.ws_token

    // Call getConsent after customer_id.value is set
    await getConsent()
  } catch (error) {
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    } else {
      displayMessage.value.message = t('error.getConsentInfo')
      console.error(error)
    }
    displayMessage.value.isShown = true
  }
}

async function initialGetCustomerInfo() {
  await decryptURL()
}

initialGetCustomerInfo()

// Active Consent -----------------------------------
async function getConsent() {
  try {
    const result = await axios({
      method: 'GET',
      url: `/api/consent/info`,
      params: {
        user_id: customer_id.value,
      },
    })
    disableAction.value = result.data.is_archived
    consentFile.value = `${window.location.origin}/api/consent/files/${result.data.file_path}`
  } catch (error) {
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    } else {
      displayMessage.value.message = t('error.getConsentInfo')
      console.error(error)
    }
    disableAction.value = true
    displayMessage.value.isShown = true
  }
}

// Confirmation -------------------------------
const confirmSent = ref(false)

function toggleConfirmSecondDialog() {
  confirmSecond.value = !confirmSecond.value
  if (success.value) {
    window.close();
  }
}

// On success consent
const success = ref(false)
const responseMessage = ref('')

async function withdrawConsent() {
  try {
    const body = {
      cid: customer_id.value,
      staff_id: staff_id.value,
      withdrawal_type: consent_method.value,
      withdrawal_destination: consent_destination.value,
      ws_token: ws_token.value,
    }
    const result = await axios.put('/api/consent/withdraw', body, getCSRFConfig())

    let responseMessageI18n = result.data.message_i18n
    success.value = responseMessageI18n == 'success.withdrawenConsent'
    confirmSecond.value = true
    disableAction.value = true
    responseMessage.value = t(`${responseMessageI18n}`)
  } catch (error) {
    // TODO: Handle error
    console.log(`Error withdraw consent.`)
  }
}

// ---------------------------------------------------

function downloadPDF() {
  window.open(consentFile.value, '_blank')
}

// -------------------------------------------
</script>
