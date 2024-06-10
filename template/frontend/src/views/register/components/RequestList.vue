<template>
  <div class="tw-font-medium">
    <p class="tw-text-base tw-ml-2">{{ t('title.requestAndDocs') }}</p>

    <div
      v-if="!isPermitted && isMinorCustomer"
      class="tw-bg-slate-200 tw-flex tw-items-center tw-pr-4 tw-py-2 tw-rounded-full tw-my-2"
    >
      <div class="tw-w-10 tw-text-center"><i class="fa-solid fa-user tw-text-slate-500"></i></div>
      <p>{{ t('title.requestToRegisterMinor') }}</p>
    </div>

    <div
      v-if="(!isPermitted && !isMinorCustomer) || (!isParentPermitted && isMinorCustomer)"
      class="tw-bg-slate-200 tw-flex tw-items-center tw-pr-4 tw-py-2 tw-rounded-full tw-my-2"
    >
      <div class="tw-w-10 tw-text-center">
        <i class="fa-solid fa-children tw-text-slate-500"></i>
      </div>
      <p>{{ t('title.requestToRegisterAdult') }}</p>
    </div>

    <div
      v-if="!isActive && isMinorCustomer"
      class="tw-bg-slate-200 tw-flex tw-items-center tw-pr-4 tw-py-2 tw-rounded-full tw-my-2"
    >
      <div class="tw-w-10 tw-text-center">
        <i class="fa-solid fa-signature tw-text-slate-500"></i>
      </div>
      <p>{{ t('title.consentForMinor') }}</p>
    </div>

    <div
      v-if="!isActive && !isMinorCustomer"
      class="tw-bg-slate-200 tw-flex tw-items-center tw-pr-4 tw-py-2 tw-rounded-full tw-my-2"
    >
      <div class="tw-w-10 tw-text-center">
        <i class="fa-solid fa-signature tw-text-slate-500"></i>
      </div>
      <p>{{ t('title.consentForAdult') }}</p>
    </div>

    <div
      v-if="
        (isMinorCustomer && isActive && isPermitted && isParentPermitted) ||
        (!isMinorCustomer && isActive && isPermitted)
      "
      class="tw-bg-slate-200 tw-flex tw-items-center tw-pr-4 tw-py-2 tw-rounded-full tw-my-2"
    >
      <p class="tw-mx-auto">{{ t('instruction.notHaveRequestAndDocs') }}</p>
    </div>
  </div>
</template>

<script lang="ts" setup>
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRoute } from 'vue-router'
const route = useRoute()

const isActive = computed(() => route.query.isActive === 'true')
const isPermitted = computed(() => route.query.isPermitted === 'true')
const isParentPermitted = computed(() => route.query.isParentPermitted === 'true')
const isMinorCustomer = computed(() => route.query.isMinorCustomer === 'true')
</script>
