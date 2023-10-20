<template>
  <div class="tw-flex tw-items-center">
    <div
      :class="{
        'tw-w-[9rem] tw-pr-2': isLoginPage,
        'tw-w-[10rem] tw-pl-1 tw-pr-3': !isLoginPage,
      }"
      class="tw-h-14 tw-flex tw-items-center tw-overflow-hidden tw-border-r"
    >
      <img src="/images/logo.webp" alt="Partner Logo" />
    </div>
    <PartnerLogo light class="tw-ml-3 tw-mt-1" />
  </div>
</template>
<script lang="ts" setup>
import PartnerLogo from '@/components/built-in/PartnerLogo.vue'

defineProps({
  isLoginPage: { type: Boolean, default: false },
})
</script>
