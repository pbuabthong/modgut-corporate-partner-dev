<template>
  <div>
    <div class="tw-my-12">
      <div class="sm:tw-text-2xl tw-text-xl tw-font-medium tw-text-center tw-my-12">
        {{ t('instruction.chooseConsentMethods') }}
      </div>
      <div class="tw-flex sm:tw-flex-row tw-flex-col tw-items-center sm:tw-items-stretch tw-justify-center sm:tw-gap-12 tw-gap-6">
        <JumboButton
          @click="router.push({ name: 'consentRequest', query: { channel: 'mobile' } })"
          :label="t('title.mobile')"
        >
          <i class="fa-solid fa-comment-sms tw-text-6xl"></i>
        </JumboButton>
        <JumboButton
          @click="router.push({ name: 'consentRequest', query: { channel: 'email' } })"
          :label="t('title.email')"
          outlined
        >
          <i class="fa-solid fa-envelope tw-text-6xl"></i>
        </JumboButton>
      </div>
    </div>
    <div class="tw-flex tw-justify-between tw-items-center">
      <Button
        @click="router.push({ name: 'registerNew' })"
        buttonType="leftSlash"
        :label="t('common.previous')"
        icon="fa-solid fa-caret-left"
        rounded
        class="c-btn-slate"
      />
    </div>
  </div>
</template>
<script lang="ts" setup>
import JumboButton from '@/components/JumboButton.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()
</script>
