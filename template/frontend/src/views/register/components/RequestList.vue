<template>
  <div class="tw-font-medium">
    <p class="tw-text-base tw-ml-2">{{ t('title.requestAndDocs') }}</p>
    <div v-if="isWithdraw">
      <div class="tw-bg-slate-200 tw-flex tw-items-center tw-p-4 tw-py-2 tw-rounded-full tw-my-2">
        <div class="tw-mr-2 tw-text-center">
          <i class="fa-solid fa-file-circle-xmark tw-text-slate-500"></i>
        </div>
        <p>{{ t('title.requestToWithdraw') }}</p>
      </div>
    </div>

    <div v-else>
      <div
        v-if="!isPartnerCustomer && isMinorCustomer"
        class="tw-bg-slate-200 tw-flex tw-items-center tw-pr-4 tw-py-2 tw-rounded-full tw-my-2"
      >
        <div class="tw-w-10 tw-text-center">
          <i class="fa-solid fa-children tw-text-slate-500"></i>
        </div>
        <p>{{ t('title.requestToRegisterMinor') }}</p>
      </div>

      <div
        v-if="
          (!isPartnerCustomer && !isMinorCustomer) || (!parentIsPartnerCustomer && isMinorCustomer)
        "
        class="tw-bg-slate-200 tw-flex tw-items-center tw-pr-4 tw-py-2 tw-rounded-full tw-my-2"
      >
        <div class="tw-w-10 tw-text-center">
          <i class="fa-solid fa-user tw-text-slate-500"></i>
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
          (isMinorCustomer && isActive && isPartnerCustomer && parentIsPartnerCustomer) ||
          (!isMinorCustomer && isActive && isPartnerCustomer)
        "
        class="tw-bg-slate-200 tw-flex tw-items-center tw-p-4 tw-py-2 tw-rounded-full tw-my-2"
      >
        <p class="tw-mx-auto">{{ t('instruction.notHaveRequestAndDocs') }}</p>
      </div>
    </div>
  </div>
</template>

<script lang="ts" setup>
import { useI18n } from 'vue-i18n'
const { t } = useI18n()

defineProps({
  isWithdraw: { type: Boolean },
  isActive: { type: Boolean },
  isPartnerCustomer: { type: Boolean },
  parentIsPartnerCustomer: { type: Boolean },
  isMinorCustomer: { type: Boolean },
})
</script>
