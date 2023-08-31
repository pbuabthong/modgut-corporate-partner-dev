<template>
  <div class="tw-bg-pri-50 tw-p-6 tw-min-h-screen">
    <Container bordered>
      <template #title>
        <div class="tw-w-48 tw-h-12 tw-flex tw-items-center tw-overflow-hidden">
          <img src="/images/logo.webp" alt="Partner Logo" />
        </div>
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

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
import LocaleSwitch from '@/components/built-in/LocaleSwitch.vue'
const router = useRouter()
</script>
