<template>
  <div class="tw-my-12">
    <div class="sm:tw-text-2xl tw-text-xl tw-font-medium tw-text-center tw-my-12">
      {{ t('instruction.chooseRegisterType') }}
    </div>
    <div class="tw-flex tw-items-center tw-justify-center sm:tw-flex-row tw-flex-col sm:tw-gap-12 tw-gap-6">
      <JumboButton @click="router.push({ name: 'registerNew' })" :label="t('title.customerNew')">
        <i class="fa-solid fa-user tw-text-5xl tw-mr-2"></i>
        <i class="fa-solid fa-plus tw-text-xl tw-absolute tw-top-8 tw-right-7"></i>
      </JumboButton>
      <JumboButton
        @click="router.push({ name: 'registerExisting' })"
        :label="t('title.customerExisting')"
        outlined
      >
        <i class="fa-solid fa-rotate tw-text-6xl"></i>
      </JumboButton>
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
