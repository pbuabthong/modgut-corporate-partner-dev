<template>
  <div class="tw-relative">
    <div class="tw-flex tw-flex-row-reverse">
      <CurrentRegistrationInfo linebreak />
    </div>
    <div class="tw-py-12">
      <div class="sm:tw-text-2xl tw-text-xl tw-font-medium tw-text-center tw-mb-12">
        {{
          route.query.isWithdraw
            ? t('instruction.chooseWithdrawConsentTypes')
            : t('instruction.chooseconsentTypes')
        }}
      </div>
      <div
        class="tw-flex sm:tw-flex-row tw-flex-col tw-items-center sm:tw-items-stretch tw-justify-center sm:tw-gap-12 tw-gap-6"
      >
        <JumboButton
          @click="
            router.push({
              name: 'consentRequest',
              query: { channel: 'mobile', ...route.query },
            })
          "
          :label="t('title.mobile')"
          :disabled="route.query.consentType == 'Partner System via Email'"
        >
          <i class="fa-solid fa-comment-sms tw-text-6xl"></i>
        </JumboButton>
        <JumboButton
          @click.native="
            router.push({ name: 'consentRequest', query: { channel: 'email', ...route.query } })
          "
          :label="t('title.email')"
          outlined
          :disabled="route.query.consentType == 'Partner System via SMS'"
        >
          <i class="fa-solid fa-envelope tw-text-6xl"></i>
        </JumboButton>
      </div>
    </div>
  </div>
</template>
<script lang="ts" setup>
import JumboButton from '@/components/JumboButton.vue'
import CurrentRegistrationInfo from '@/views/register/components/CurrentRegistrationInfo.vue'
import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()
</script>
