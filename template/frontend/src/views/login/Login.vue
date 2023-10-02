<template>
  <div>
    <BoxContainer>
      <div class="tw-flex tw-justify-between tw-items-center tw-mb-6">
        <BothLogo />
        <LocaleSwitch />
      </div>
      <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
        {{ displayMessage.message }}
      </Message>
      <div>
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
      <div class="text-right">
        <Button
          @click="login"
          :label="t('title.login')"
          icon="fa-solid fa-right-to-bracket"
          buttonType="rightSlash"
          size="large"
          class="c-btn-pri"
        />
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
    redirectPath ? router.push(redirectPath) : router.push({ name: 'home' })
  } catch (error) {
    displayMessage.isShown = true
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.message = e.isI18n ? t(e.message) : e.message
    }
  }
}

// -----------------------------------

// CSRF Token ------------------------

axios.get('/api/auth/csrf')

// -----------------------------------
</script>
