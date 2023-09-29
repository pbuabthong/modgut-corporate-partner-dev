<template>
  <div>
    <BoxContainer>
      <PartnerLogo />
      <div>
        <InputBox id="email" :label="t('title.email')" class="tw-mb-3" v-model="email" :placeholder="t('instruction.enterLoginUser')" />
        <InputBox id="password" :label="t('title.password')" v-model="password" type="password" :placeholder="t('instruction.enterPassword')" />
      </div>
      <hr class="tw-my-6" />
      <div class="text-right">
        <Button :label="t('title.login')" icon="fa-solid fa-right-to-bracket" buttonType="rightSlash" size="large" class="c-btn-pri" />
      </div>
    </BoxContainer>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'
import BoxContainer from '@/components/BoxContainer.vue'
import InputBox from '@/components/InputBox.vue'
import Button from '@/components/Button.vue'

import { useI18n } from 'vue-i18n'
import PartnerLogo from '@/components/built-in/PartnerLogo.vue'
const { t } = useI18n()

const email = ref('')
const password = ref('')
</script>
