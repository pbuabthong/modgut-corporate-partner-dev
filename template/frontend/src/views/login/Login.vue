<template>
  <div>
    <BoxContainer>
      <div
        class="tw-flex xl:tw-flex-row tw-flex-col tw-justify-between xl:tw-items-center xl:tw-mb-8 tw-mb-2"
      >
        <BothLogo
          isLoginPage
          class="xl:tw-mb-0 tw-mb-3 tw-flex tw-items-center tw-justify-center xl:tw-order-first tw-order-last"
        />
        <LocaleSwitch class="tw-flex tw-flex-row-reverse xl:tw-mt-5 tw-mb-3 tw-mt-1" />
      </div>
      <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
        {{ displayMessage.message }}
      </Message>
      <div class="tw-mb-10">
        <InputBox
          id="identifier"
          :label="t('title.user')"
          class="tw-mb-3"
          v-model="identifier"
          @onPressEnter="login"
          :placeholder="t('instruction.enterLoginUser')"
        />
        <InputBox
          id="password"
          :label="t('title.password')"
          v-model="password"
          type="password"
          @onPressEnter="login"
          :placeholder="t('instruction.enterPassword')"
        />
      </div>
      <hr class="tw-my-6" />
      <div class="tw-flex">
        <span
          class="text-left tw-flex tw-justify-center tw-items-center tw-gap-2 tw-font-medium c-btn-pri-text"
          @click="router.push({ name: 'loginOTP' })"
        >
          <i class="fa-solid fa-envelope"></i>
          {{ t('action.logInWithOTP') }}
        </span>
        <div class="text-right tw-flex-auto">
          <Button
            @click="login"
            :label="t('title.login')"
            icon="fa-solid fa-right-to-bracket"
            size="large"
            :isLoading="isLoading"
            :disabled="isLoading"
            class="c-btn-pri"
          />
        </div>
      </div>
    </BoxContainer>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'

import BoxContainer from '@/components/BoxContainer.vue'
import InputBox from '@/components/InputBox.vue'
import Button from '@/components/Button.vue'
import BothLogo from '@/components/built-in/BothLogo.vue'
import Message from 'primevue/message'
import LocaleSwitch from '@/components/built-in/LocaleSwitch.vue'

import { refreshPartnerStore } from '@/stores/partner'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

// Login ----------------------------

import axios, { AxiosError } from 'axios'
import { getCSRFConfig } from '@/utils/auth'

import { useLoading } from '@/composables/loading'
import { getDefaultLandingRoute } from '@/utils/route'
const { isLoading, setLoading } = useLoading(false)

const identifier = ref('')
const password = ref('')

async function login() {
  try {
    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // Auto focus on first invalid input
    if (!identifier.value)
      return (document.getElementById('identifier') as HTMLInputElement).focus()
    if (!password.value) return (document.getElementById('password') as HTMLInputElement).focus()

    // Send login request
    const body = { identifier: identifier.value, password: password.value }
    const result = await axios.post('/api/auth/login/username', body, getCSRFConfig())

    // If the returned result has `ref_code`, redirect to OTP page
    if (result.data.ref_code) {
      return router.push({
        name: 'loginOTP',
        query: {
          ...route.query,
          refCode: result.data.ref_code,
          destination: identifier.value,
          otp_token: result.data.otp_token, // On development, display OTP token
        },
      })
    }

    // Refresh partner data in the store
    await refreshPartnerStore()

    // Go to the next page (dashboard or the page before login)
    const redirectPath = route.query.next as string
    redirectPath
      ? router.push(redirectPath)
      : router.push({ name: getDefaultLandingRoute(result.data.system_roles[0]) })
  } catch (error) {
    displayMessage.value.isShown = true
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    }
  } finally {
    setLoading(false)
  }
}

// -----------------------------------
</script>
