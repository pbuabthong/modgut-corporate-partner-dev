<template>
  <div class="tw-relative">
    <div class="tw-py-12">
      <div class="sm:tw-text-2xl tw-text-xl tw-font-medium tw-text-center tw-mb-12">
        <span v-if="route.query.isWithdraw === 'true'">{{
          t('instruction.chooseConsentWithdrawalAlternativeMethods')
        }}</span>
        <span v-else>{{ t('instruction.chooseConsentAlternativeMethods') }}</span>
      </div>
      <div class="tw-flex tw-items-stretch tw-justify-center tw-gap-12">
        <JumboButton
          @click="router.push({ name: 'consentPrint', query: route.query })"
          :label="t('title.consentPaper')"
          :sublabel="
            route.query.isWithdraw === 'true'
              ? t('instruction.paperWithdrawConsent')
              : t('instruction.paperConsent')
          "
        >
          <i class="fa-solid fa-print tw-text-6xl"></i>
        </JumboButton>
      </div>
    </div>
    <div class="tw-flex tw-justify-between tw-items-center">
      <Button
        @click="goBack"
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

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

// Remove query channel from route path
function goBack() {
  const query = route.query
  delete query['channel']
  router.push({ name: 'consentTypes', query: query })
}
</script>
