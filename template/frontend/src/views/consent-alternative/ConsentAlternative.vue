<template>
  <div class="tw-relative">
    <div class="tw-absolute tw-right-0">
      <CustomerInfoWithHN :is-break-line="true" />
    </div>
  <div class="tw-relative">
    <div class="tw-absolute tw-right-0">
      <CustomerInfoWithHN :is-break-line="true" />
    </div>
    <div class="tw-my-12">
      <div class="sm:tw-text-2xl tw-text-xl tw-font-medium tw-text-center tw-my-12">
        {{ t('instruction.chooseConsentAlternativeMethods') }}
      </div>


      <div class="tw-flex tw-items-stretch tw-justify-center tw-gap-12">
        <JumboButton
          @click="router.push({ name: 'consentPrint', query: { cid: route.query.cid } })"
          :label="t('title.consentPaper')"
          :sublabel="t('instruction.paperConsent')"
        >
          <i class="fa-solid fa-print tw-text-6xl"></i>
        </JumboButton>
      </div>
    </div>
    <div class="tw-flex tw-justify-between tw-items-center">
      <Button
        @click="router.push({ name: 'consentTypes', query: { cid: route.query.cid } })"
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
import CustomerInfoWithHN from '@/views/customer-info/components/CustomerInfoWithHN.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()
</script>
