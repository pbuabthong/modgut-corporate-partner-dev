<template>
  <template v-if="isRequestSent">
    
    <FormVerify
      :destination="destination"
      :refCode="refCode"
      :isCounting="isCounting"
      v-model:displayMessage="displayMessage"
      :hasPasswordDisplayMessage="hasPasswordDisplayMessage"
      :disabled="isLoading || isForceDisabled"
      @resend="sendOTPRequest"
    />
  </template>
  <FormOTP
    v-else
    v-model:destination="destination"
    v-model:displayMessage="displayMessage"
    :disabled="isLoading || isForceDisabled"
    @send="sendOTPRequest"
  />
</template>
<script lang="ts" setup>
import { onBeforeMount, ref } from 'vue'

import FormOTP from './components/FormOTP.vue'
import FormVerify from './components/FormVerify.vue'

import { useRoute } from 'vue-router'
const route = useRoute()

import { useDirty } from '@/composables/dirty'
const { isDirty, setDirty } = useDirty()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()
const { displayMessage: hasPasswordDisplayMessage } = useDisplayMessage()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

import { useI18n } from 'vue-i18n'
const { t } = useI18n()


// Send OTP Request -------------------------------------------------------------

import axios, { AxiosError } from 'axios'
import { getCSRFConfig } from '@/utils/auth'
import { INITIAL_DISPLAY_STATE } from '@/defaults'

const isRequestSent = ref(false)
const isCounting = ref(false)
const refCode = ref('')
const destination = ref('')

const isForceDisabled = ref(false)

async function sendOTPRequest(dest: string) {
  try {
    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // Send OTP request
    const body = { destination: dest }
    const result = await axios.post('/api/auth/login/request-otp', body, getCSRFConfig())

    // Set ref code
    refCode.value = result.data.ref_code

    // Display OTP token if exists
    if (result.data.otp_token) alert(result.data.otp_token)

    if (!isDirty.value) setDirty()
    if (!isRequestSent.value) isRequestSent.value = true
    isCounting.value = !isCounting.value

    // Notify if user has usable password
    if (result.data.has_password) {
      hasPasswordDisplayMessage.value.severity = 'warn'
      hasPasswordDisplayMessage.value.message = t('instruction.hasUsablePassword')
      hasPasswordDisplayMessage.value.isShown = true
    }

    // Reset display message
    displayMessage.value = { ...INITIAL_DISPLAY_STATE }
  } catch (error) {
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
      displayMessage.value.isShown = true
      isForceDisabled.value = !!error.response?.data.disable_form
    }
  } finally {
    setLoading(false)
  }
}

// -----------------------------------------------------------------------------

// Check OTP Request Sent ------------------------------------------------------

onBeforeMount(() => {
  // Check if OTP request has been sent
  if (!route.query.refCode || !route.query.destination) return
  refCode.value = route.query.refCode as string
  destination.value = route.query.destination as string
  isRequestSent.value = true
  if (route.query.otp_token) alert(route.query.otp_token)
})

// -----------------------------------------------------------------------------
</script>
