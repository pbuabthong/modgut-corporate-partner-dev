<template>
  <div>
    <BoxContainer>
      <div class="tw-flex tw-justify-center tw-mb-6">
        <BothLogo />
      </div>
      <div>
        <InputBox
          id="email"
          :label="t('title.email')"
          class="tw-mb-3"
          v-model="email"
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

const email = ref('')
const password = ref('')
</script>
