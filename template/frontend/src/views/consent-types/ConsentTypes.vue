<template>
  <div class="tw-relative">
    <div class="tw-flex xl:tw-absolute">
      <RequestList />
    </div>
    <div class="tw-flex tw-flex-row-reverse md:tw-absolute md:tw-right-0 md:tw-top-0">
      <CurrentRegistrationInfo linebreak />
    </div>
    <div class="tw-py-12">
      <div class="sm:tw-text-2xl tw-text-xl tw-font-medium tw-text-center tw-mb-12">
        <div v-html="getTitle"></div>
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
        >
          <i class="fa-solid fa-comment-sms tw-text-6xl"></i>
        </JumboButton>
        <JumboButton
          @click.native="
            router.push({ name: 'consentRequest', query: { channel: 'email', ...route.query } })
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
import { computed } from 'vue'

import JumboButton from '@/components/JumboButton.vue'
import RequestList from '@/views/register/components/RequestList.vue'
import CurrentRegistrationInfo from '@/views/register/components/CurrentRegistrationInfo.vue'
import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

// --------------------------------------------------------------------------

const getTitle = computed(() => {
  if (route.query.isWithdraw) {
    return t('instruction.chooseWithdrawConsentTypes')
  } else if (route.query.isActive && !route.query.isPermitted) {
    return `${t('instruction.chooseconsentTypes[1]')}<br>${t('instruction.chooseconsentTypes[2]')}`
  } else if (!route.query.isActive && !route.query.isPermitted && route.query.isExistingCustomer) {
    return `${t('instruction.chooseconsentTypes[1]')}<br>${t(
      'instruction.chooseconsentTypes[2]'
    )} ${t('instruction.chooseconsentTypes[3]')}`
  } else if (!route.query.isActive && route.query.isPermitted) {
    return `${t('instruction.chooseconsentTypes[0]')}`
  }
  return `${t('instruction.chooseconsentTypes[0]')}`
})
</script>
