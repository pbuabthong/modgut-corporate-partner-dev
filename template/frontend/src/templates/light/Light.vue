<template>
  <div class="tw-bg-pri-50 tw-p-6 tw-min-h-screen">
    <Container bordered>
      <template #title>
        <BothLogo />
      </template>
      <template #headerRight>
        <div class="tw-flex tw-items-center">
          <div class="tw-border-r tw-mr-6 tw-pr-6">
            <LocaleSwitch />
          </div>
          <Button
            @click="router.push({ name: 'home' })"
            buttonType="rightSlash"
            :label="t('common.leave')"
            icon="fa-solid fa-xmark"
            rounded
            class="c-btn-slate"
          />
        </div>
      </template>
      <RouterView />
    </Container>
  </div>
</template>
<script lang="ts" setup>
import Container from '@/components/Container.vue'
import Button from '@/components/Button.vue'
import BothLogo from '@/components/built-in/BothLogo.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
import LocaleSwitch from '@/components/built-in/LocaleSwitch.vue'
const router = useRouter()
</script>
