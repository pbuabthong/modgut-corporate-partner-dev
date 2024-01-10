<template>
  <div
    v-if="affiliate"
    class="tw-bg-pri-950 tw-border tw-border-pri-950 tw-px-4 tw-py-2.5 tw-rounded tw-text-white tw-font-medium tw-truncate"
  >
    {{ affiliate.name }}
    <span v-if="affiliate.location">({{ affiliate.location }})</span>
  </div>
</template>
<script lang="ts" setup>
import { accountAuthStore } from '@/stores/auth'
import { computed } from 'vue'

const affiliate = computed(() => accountAuthStore.affiliate)
</script>
