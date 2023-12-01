<template>
  <FormVerify
    v-if="isRequestSent"
    :destination="destination"
    :refCode="refCode"
    :isCounting="isCounting"
    v-model:displayMessage="displayMessage"
    :disabled="isForceDisabled"
    @resend="sendOTPRequest"
  />
  <FormOTP
    v-else
    v-model:destination="destination"
    v-model:displayMessage="displayMessage"
    :disabled="isForceDisabled"
    @send="sendOTPRequest"
  />
</template>
<script lang="ts" setup>
import { ref } from 'vue'

import FormOTP from './components/FormOTP.vue'
import FormVerify from './components/FormVerify.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useDirty } from '@/composables/dirty'
const { isDirty, setDirty } = useDirty()

const isRequestSent = ref(false)
const isCounting = ref(false)
const refCode = ref('')
const destination = ref('')

// Send OTP Request -------------------------------------------------------------

import axios, { AxiosError } from 'axios'
import { getResponseErrorMessage } from '@/utils/error'
import { getCSRFConfig } from '@/utils/auth'
import { INITIAL_DISPLAY_STATE } from '@/assets/default'
import { IDisplayMessage } from '@/types'

const displayMessage = ref<IDisplayMessage>({ ...INITIAL_DISPLAY_STATE })
const isForceDisabled = ref(false)

async function sendOTPRequest(dest: string) {
  try {
    const body = { destination: dest }
    const result = await axios.post('/api/auth/login/request-otp', body, getCSRFConfig())
    // On sent success
    refCode.value = result.data.ref_code
    alert(result.data.otp_token) // TODO: Remove this when sender is implemented
    if (!isDirty.value) setDirty()
    if (!isRequestSent.value) isRequestSent.value = true
    isCounting.value = !isCounting.value
    // Reset display message
    displayMessage.value = { ...INITIAL_DISPLAY_STATE }
  } catch (error) {
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.isI18n ? t(e.message) : e.message
      displayMessage.value.isShown = true
      isForceDisabled.value = !!error.response?.data.disable_form
    }
  }
}

// -----------------------------------------------------------------------------
</script>
