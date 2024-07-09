<template>
  <div class="tw-flex tw-items-center">
    <div
      :class="{
        'tw-w-[9rem] tw-pr-2': isLoginPage,
        'tw-w-[10rem] tw-pl-1 tw-pr-3': !isLoginPage,
        'tw-border-r': partnerLogoUrl,
      }"
      class="tw-h-14 tw-flex tw-items-center tw-overflow-hidden"
    >
      <img src="/images/logo.webp" alt="Modgut Logo" />
    </div>
    <PartnerLogo light class="tw-ml-3" />
  </div>
</template>
<script lang="ts" setup>
import PartnerLogo from '@/components/built-in/PartnerLogo.vue'

import { partnerLogoUrl } from '@/stores/partner'

defineProps({
  isLoginPage: { type: Boolean, default: false },
})
</script>
