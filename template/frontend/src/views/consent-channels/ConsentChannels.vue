<template>
  <div class="tw-my-12">
    <div class="tw-text-2xl tw-font-medium tw-text-center tw-my-12">
      {{ t('instruction.chooseConsentChannels') }}
    </div>
    <div class="tw-grid tw-grid-cols-2 tw-gap-12 tw-w-1/3 tw-mx-auto">
      <button
        @click="router.push({ name: 'consentRequest', query: { via: 'mobile' } })"
        class="c-btn c-btn-customer-dark tw-flex tw-flex-col tw-justify-start"
      >
        <div
          class="tw-w-32 tw-aspect-square tw-rounded-full tw-flex tw-items-center tw-justify-center tw-border-2 tw-relative"
        >
          <i class="fa-solid fa-comment-sms tw-text-6xl"></i>
        </div>
        <div class="tw-text-2xl tw-font-medium tw-mt-6">{{ t('title.mobile') }}</div>
      </button>
      <button
        @click="router.push({ name: 'consentRequest', query: { via: 'email' } })"
        class="c-btn c-btn-customer-light tw-flex tw-flex-col tw-justify-start"
      >
        <div
          class="tw-w-32 tw-aspect-square tw-rounded-full tw-flex tw-items-center tw-justify-center tw-border-2 tw-border-pri-800 hover:tw-border-pri-900 tw-relative"
        >
          <i class="fa-solid fa-envelope tw-text-6xl"></i>
        </div>
        <div class="tw-text-2xl tw-font-medium tw-mt-6">{{ t('title.email') }}</div>
      </button>
    </div>
  </div>
</template>
<style scoped>
.c-btn-customer {
  @apply tw-px-6 tw-py-24 tw-rounded-3xl tw-border-2 tw-border-pri-800 hover:tw-border-pri-900 tw-flex tw-items-center tw-justify-center tw-shadow-lg;
}
.c-btn-customer-dark {
  @apply c-btn-customer tw-bg-pri-800 hover:tw-bg-pri-900 tw-text-white;
}
.c-btn-customer-light {
  @apply c-btn-customer tw-bg-white tw-text-pri-800 hover:tw-text-pri-900;
}
</style>
<script lang="ts" setup>
import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()
</script>
