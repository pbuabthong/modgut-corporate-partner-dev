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
          <span class="tw-flex tw-flex-col tw-justify-center tw-items-center tw-text-center"
            >{{ t("instruction.sendOtpTo") }}</span
          >
          <InputBox
            id="identifier"
            class="tw-mb-3 tw-mt-5"
            v-model="identifier"
            :placeholder="t('instruction.enterOTPUser')"
          />
        </div>
      </div>
      <hr class="tw-my-6" />
      <div class="tw-flex">
        <a
          class="text-left tw-flex tw-justify-center tw-items-center tw-gap-2 tw-font-medium tw-text-teal-900"
          href="/login"
        >
          <i class="fa-solid fa-arrow-left"></i>
          {{ t('action.backToLogin') }}
        </a>
        <div class="text-right tw-flex-auto">
          <Button
            :label="t('action.receiveOTP')"
            icon="fa-solid fa-paper-plane"
            size="large"
            class="c-btn-pri"
            @click="emit('sendOtp')"
          />
        </div>
      </div>
    </BoxContainer>
  </div>
</template>
<script lang="ts" setup>
import BoxContainer from '@/components/BoxContainer.vue'
import InputBox from '@/components/InputBox.vue'
import Button from '@/components/Button.vue'
import BothLogo from '@/components/built-in/BothLogo.vue'
import LocaleSwitch from '@/components/built-in/LocaleSwitch.vue'

import { useI18n } from 'vue-i18n'
import { ref } from 'vue'
const { t } = useI18n()
const emit = defineEmits(['sendOtp'])

const identifier = ref('')

</script>
