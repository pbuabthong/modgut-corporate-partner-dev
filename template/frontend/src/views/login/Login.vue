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
        <a
          class="text-left tw-flex tw-justify-center tw-items-center tw-gap-2 tw-font-medium tw-text-teal-900"
          href="/login/otp"
        >
          <i class="fa-solid fa-envelope"></i>
          {{ t('action.LogInWithTemporaryPass') }}
        </a>
        <div class="text-right tw-flex-auto">
          <Button
            @click="login"
            :label="t('title.login')"
            icon="fa-solid fa-right-to-bracket"
            size="large"
            class="c-btn-pri"
          />
        </div>
      </div>
    </BoxContainer>
  </div>
</template>
<script lang="ts" setup>
import { reactive, ref } from 'vue'
import BoxContainer from '@/components/BoxContainer.vue'
import InputBox from '@/components/InputBox.vue'
import Button from '@/components/Button.vue'
import BothLogo from '@/components/built-in/BothLogo.vue'
import Message from 'primevue/message'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

// Login ----------------------------

const identifier = ref('')
const password = ref('')

const displayMessage = reactive({ isShown: false, severity: 'error', message: '' })

import axios, { AxiosError } from 'axios'
import { getCSRFConfig } from '@/utils/auth'
import { getResponseErrorMessage } from '@/utils/error'
import LocaleSwitch from '@/components/built-in/LocaleSwitch.vue'
async function login() {
  // Auto focus on first invalid input
  if (!identifier.value) return (document.getElementById('identifier') as HTMLInputElement).focus()
  if (!password.value) return (document.getElementById('password') as HTMLInputElement).focus()
  // Send login request
  const body = { identifier: identifier.value, password: password.value }
  try {
    await axios.post('/api/auth/login/username', body, getCSRFConfig())
    // TODO: Save user info to store
    const redirectPath = route.query.next as string
    redirectPath ? router.push(redirectPath) : router.push({ name: 'dashboard' })
  } catch (error) {
    displayMessage.isShown = true
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.message = e.isI18n ? t(e.message) : e.message
    }
  }
}

// -----------------------------------
</script>
