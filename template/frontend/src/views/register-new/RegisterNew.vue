<template>
  <div
    class="tw-gap-12 tw-my-12 tw-flex tw-flex-col tw-text-center tw-justify-center tw-items-center"
  >
    <div class="sm:tw-text-2xl tw-text-xl tw-font-medium">
      {{ t('instruction.chooseAgeRange') }}
    </div>
    <CurrentRegistrationInfo />
    <div
      class="tw-flex tw-items-center tw-justify-center sm:tw-flex-row tw-flex-col sm:tw-gap-12 tw-gap-6"
    >
      <JumboButton
        @click="router.push({ name: 'registerNewAdult', query: { ...route.query } })"
        :label="t('title.adult')"
        :sublabel="`(${t('instruction.adultAgeRange')})`"
        outlined
        :disabled="!currentAffiliate"
      >
        <i class="fa-solid fa-user tw-text-6xl"></i>
      </JumboButton>
      <JumboButton
        @click="router.push({ name: 'registerNewMinor', query: { ...route.query } })"
        :label="t('title.minor')"
        :sublabel="`(${t('instruction.minorAgeRange')})`"
        :disabled="!currentAffiliate"
      >
        <i class="fa-solid fa-children tw-text-6xl"></i>
      </JumboButton>
    </div>
    <Message v-if="!currentAffiliate" severity="warn" :closable="false" class="tw-mt-12">
      {{ t('instruction.affiliateRequiredToRegisterKit') }}
    </Message>
  </div>
  <div class="tw-flex tw-justify-between tw-items-center tw-w-full">
      <Button
        @click="router.go(-1)"
        buttonType="leftSlash"
        :label="t('common.previous')"
        icon="fa-solid fa-caret-left"
        rounded
        class="c-btn-slate"
      />
    </div>
</template>
<script lang="ts" setup>
import { computed } from 'vue'

import Message from 'primevue/message'
import JumboButton from '@/components/JumboButton.vue'
import CurrentRegistrationInfo from '../register/components/CurrentRegistrationInfo.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

// Current Account ----------------------------------------

import { accountAuthStore } from '@/stores/auth'

const currentAffiliate = computed(() => accountAuthStore.affiliate?.id)

// --------------------------------------------------------
</script>
