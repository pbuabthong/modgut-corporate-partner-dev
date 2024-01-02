<template>
  <div>
    <div class="tw-my-12">
      <div class="sm:tw-text-2xl tw-text-xl tw-font-medium tw-text-center tw-my-12">
        {{ t('instruction.chooseconsentTypes') }}
      </div>
      <div class="tw-mb-12">
        <CustomerInfoWithHN :is-break-line="false" />
      </div>
      <div
        class="tw-flex sm:tw-flex-row tw-flex-col tw-items-center sm:tw-items-stretch tw-justify-center sm:tw-gap-12 tw-gap-6"
      >
        <JumboButton
          @click="
            router.push({
              name: 'consentRequest',
              query: { channel: 'mobile', cid: route.query.cid },
            })
          "
          :label="t('title.mobile')"
        >
          <i class="fa-solid fa-comment-sms tw-text-6xl"></i>
        </JumboButton>
        <JumboButton
          @click="
            router.push({
              name: 'consentRequest',
              query: { channel: 'email', cid: route.query.cid },
            })
          "
          :label="t('title.email')"
          outlined
        >
          <i class="fa-solid fa-envelope tw-text-6xl"></i>
        </JumboButton>
      </div>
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
