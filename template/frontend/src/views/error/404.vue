<template>
  <div class="tw-flex tw-justify-center">
    <div class="tw-shadow-lg tw-rounded-3xl tw-p-6 tw-py-16 tw-text-center">
      <i class="fa-regular fa-face-sad-tear fa-5x tw-mb-6 tw-text-pri-900"></i>
      <div class="tw-text-2xl tw-font-medium">{{ t('error.pageNotFound.title') }}</div>
      <div class="tw-text-base tw-mt-3">{{ t('error.pageNotFound.description') }}</div>
      <div class="tw-mt-6 tw-flex tw-items-center tw-justify-center tw-gap-2">
        <Button
          :label="t('common.previous')"
          icon="fa-solid fa-caret-left"
          buttonType="leftSlash"
          rounded
          class="c-btn-slate"
          @click="router.go(-1)"
        >
        </Button>
        <Button
          :label="t('error.pageNotFound.backToHome')"
          icon="fa-solid fa-home"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
          @click="router.push({ name: 'dashboard' })"
        >
        </Button>
      </div>
    </div>
  </div>
</template>
<script lang="ts" setup>
import Button from '@/components/Button.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()
</script>
