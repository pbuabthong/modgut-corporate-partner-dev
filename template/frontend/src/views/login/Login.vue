<template>
  <div>
    <BoxContainer>
      <div class="tw-flex tw-justify-center tw-mb-6">
        <BothLogo />
      </div>
      <div>
        <InputBox
          id="email"
          :label="t('title.user')"
          class="tw-mb-3"
          v-model="identifier"
          :placeholder="t('instruction.enterLoginUser')"
        />
        <InputBox
          id="password"
          :label="t('title.password')"
          v-model="password"
          type="password"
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
import { ref } from 'vue'
import BoxContainer from '@/components/BoxContainer.vue'
import InputBox from '@/components/InputBox.vue'
import Button from '@/components/Button.vue'
import BothLogo from '@/components/built-in/BothLogo.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

// Login ----------------------------

const identifier = ref('')
const password = ref('')

import axios from 'axios'
import { getCSRFConfig } from '@/utils/auth'
async function login() {
  const body = { identifier, password }
  try {
    const result = await axios.post('/api/auth/login/username', body, getCSRFConfig())
    // TODO: Save user info to store
    router.push({ name: 'home' })
  } catch (error) {
    // TODO: show error message
  }
}

// ----------------------------
</script>
