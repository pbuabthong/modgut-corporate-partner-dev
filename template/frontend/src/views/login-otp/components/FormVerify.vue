<template>
  <div>
    <BoxContainer>
      <div
        class="tw-flex xl:tw-flex-row tw-flex-col tw-justify-between xl:tw-items-center xl:tw-mb-6 tw-mb-1"
      >
        <BothLogo
          isLoginPage
          class="xl:tw-mb-0 tw-mb-3 tw-flex tw-items-center tw-justify-center xl:tw-order-first tw-order-last"
        />
        <LocaleSwitch class="tw-flex tw-flex-row-reverse xl:tw-mt-5 tw-mb-3 tw-mt-1" />
      </div>

      <div class="tw-flex tw-flex-col tw-justify-center tw-items-center tw-gap-5 tw-pt-5">
        <div class="tw-text-8xl tw-text-teal-900">
          <i class="fa-solid fa-comment-dots"></i>
        </div>
        <span class="tw-text-xl tw-font-bold tw-text-teal-900">{{ t('common.verification') }}</span>
        <div class="tw-w-full">
          <span class="tw-flex tw-flex-col tw-justify-center tw-items-center tw-text-center">
            {{ t('instruction.youWillReceiveOtp') }}
          </span>
          <div class="tw-mb-3 tw-mt-6 tw-text-sm tw-font-normal">
            <Message
              v-if="displayMessage.isShown"
              :severity="displayMessage.severity"
              :closable="false"
            >
              {{ displayMessage.message }}
            </Message>
            <InputBox
              id="otp-code"
              type="mask"
              v-model="otpCode"
              :placeholder="t('common.otp')"
              mask="999999"
              v-model:invalid="validationState.state"
              v-model:errorMessage="validationState.message"
            >
              <template #suffixButton>
                <Button
                  @click="emit('sendOTP')"
                  :disabled="isCounting || isLoading"
                  :class="{
                    'c-btn-slate': isCounting,
                    'c-btn-pri active:tw-scale-100': !isCounting,
                  }"
                  class="tw-text-sm"
                >
                  <span>{{ t('action.resendOtp') }}</span>
                  <span v-if="isCounting">&nbsp;[{{ cooldownTime }}]</span>
                </Button>
              </template>
            </InputBox>
          </div>
          <span class="tw-text-xs tw-text-slate-700">Ref code: {{ refCode }}</span>
        </div>
      </div>
      <hr class="tw-my-6" />
      <div class="tw-flex">
        <span
          class="text-left tw-flex tw-justify-center tw-items-center tw-gap-2 tw-font-medium c-btn-pri-text"
          @click="router.push({ name: 'login' })"
        >
          <i class="fa-solid fa-arrow-left"></i>
          {{ t('action.backToLogin') }}
        </span>
        <div class="text-right tw-flex-auto tw-w-2/4">
          <CButton
            :label="t('common.confirm')"
            icon="fa-solid fa-caret-right"
            size="large"
            @click="verifyOTP"
            :disabled="isLoading"
            class="c-btn-pri"
          />
        </div>
      </div>
    </BoxContainer>
  </div>
</template>
<script lang="ts" setup>
import { ref, watch } from 'vue'

import Button from 'primevue/button'
import Message from 'primevue/message'
import InputBox from '@/components/InputBox.vue'
import BoxContainer from '@/components/BoxContainer.vue'
import BothLogo from '@/components/built-in/BothLogo.vue'
import LocaleSwitch from '@/components/built-in/LocaleSwitch.vue'
import CButton from '@/components/Button.vue'

const props = defineProps({
  refCode: { type: String, default: '' },
  isCounting: { type: Boolean, default: false },
})
const emit = defineEmits(['sendOTP'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

const otpCode = ref('')
const cooldownTime = ref(30)
const isCounting = ref(false)

// Trigger countdown when isCounting changed
watch(
  () => props.isCounting,
  () => countCooldown()
)

// Trigger countdown
const countCooldown = () => {
  isCounting.value = true
  const cooldownInterval = setInterval(() => {
    cooldownTime.value--
    if (cooldownTime.value != 0) return
    clearInterval(cooldownInterval)
    cooldownTime.value = 30
    isCounting.value = false
  }, 1000)
}

// Submit OTP Request ----------------------------------------------------------

import axios, { AxiosError } from 'axios'
import { getCSRFConfig } from '@/utils/auth'
import { ValidationError } from 'joi'
import { VALIDATION_STATE_INIT_STATE } from '@/defaults/form'
import { IValidationState } from '@/types/form'
import { validateOTPCode } from '../validators/otp'
import { INITIAL_DISPLAY_STATE } from '@/assets/default'
import { getResponseErrorMessage } from '@/utils/error'

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

const validationState = ref<IValidationState>({ ...VALIDATION_STATE_INIT_STATE })
const displayMessage = ref({ ...INITIAL_DISPLAY_STATE })

async function verifyOTP() {
  try {
    setLoading(true)
    // Validate OTP code
    const validation = validateOTPCode(otpCode.value)
    if (validation.error) throw validation.error
    // Verify OTP code
    const body = { otpCode: otpCode.value, refCode: props.refCode }
    await axios.put('/api/auth/login/otp', body, getCSRFConfig())
    router.push({ name: 'dashboard' })
  } catch (error) {
    if (error instanceof ValidationError) {
      validationState.value.state = true
      validationState.value.message = error.message
    } else if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.isI18n ? t(e.message) : e.message
    }
  } finally {
    setLoading(false)
  }
}

// -----------------------------------------------------------------------------
</script>
