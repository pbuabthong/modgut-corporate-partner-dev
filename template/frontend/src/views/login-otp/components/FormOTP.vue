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
          <i class="fa-solid fa-envelope-open-text"></i>
        </div>
        <span class="tw-text-xl tw-font-bold tw-text-teal-900">{{ t('common.verification') }}</span>
        <div class="tw-w-full">
          <span class="tw-flex tw-flex-col tw-justify-center tw-items-center tw-text-center">
            {{ t('instruction.sendOtpTo') }}
          </span>
          <Message
            v-if="displayMessage.isShown"
            :severity="displayMessage.severity"
            :closable="false"
          >
            {{ displayMessage.message }}
          </Message>
          <InputBox
            id="destination"
            :placeholder="t('instruction.enterOTPUser')"
            v-model="dest"
            v-model:invalid="validationState.state"
            v-model:errorMessage="validationState.message"
            class="tw-mb-3 tw-mt-5"
          />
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
        <div class="text-right tw-flex-auto">
          <Button
            :label="t('action.receiveOTP')"
            icon="fa-solid fa-paper-plane"
            size="large"
            class="c-btn-pri"
            :disabled="disabled"
            @click="sendOTP"
          />
        </div>
      </div>
    </BoxContainer>
  </div>
</template>
<script lang="ts" setup>
import { computed, ref, PropType } from 'vue'

import BoxContainer from '@/components/BoxContainer.vue'
import InputBox from '@/components/InputBox.vue'
import Button from '@/components/Button.vue'
import BothLogo from '@/components/built-in/BothLogo.vue'
import LocaleSwitch from '@/components/built-in/LocaleSwitch.vue'
import Message from 'primevue/message'

import { IDisplayMessage } from '@/types'
import { INITIAL_DISPLAY_STATE } from '@/assets/default'

const props = defineProps({
  destination: { type: String, required: true },
  disabled: { type: Boolean, default: false },
  displayMessage: {
    type: Object as PropType<IDisplayMessage>,
    default: { ...INITIAL_DISPLAY_STATE },
  },
})
const emit = defineEmits(['update:destination', 'send'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

// Submit OTP Request ----------------------------------------------------------

import { ValidationError } from 'joi'
import { IValidationState } from '@/types/form'
import { VALIDATION_STATE_INIT_STATE } from '@/defaults/form'
import { validateDestination } from '../validators/destination'

const validationState = ref<IValidationState>({ ...VALIDATION_STATE_INIT_STATE })

const dest = computed({
  get() {
    return props.destination
  },
  set(val: string) {
    emit('update:destination', val)
  },
})

async function sendOTP() {
  try {
    // Validate destination
    const validation = validateDestination(dest.value)
    if (validation.error) throw validation.error
    emit('send', dest.value)
  } catch (error) {
    if (error instanceof ValidationError) {
      validationState.value.state = true
      validationState.value.message = error.message
    }
  }
}

// -----------------------------------------------------------------------------
</script>
