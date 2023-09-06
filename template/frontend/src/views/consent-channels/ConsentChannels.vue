<template>
  <div>
    <div class="tw-my-12">
      <div class="tw-text-2xl tw-font-medium tw-text-center tw-my-12">
        {{ t('instruction.chooseConsentChannels') }}
      </div>
      <div class="tw-flex tw-items-stretch tw-justify-center tw-gap-12">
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
