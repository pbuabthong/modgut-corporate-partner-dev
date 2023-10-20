<template>
  <div class="vz-card">
    <div class="tw-text-center tw-mb-6">
      <div class="tw-text-base tw-font-medium">{{ title }}</div>
      <div v-if="subtitle" class="tw-text-xs tw-text-slate-500 tw-mt-1">({{ subtitle }})</div>
    </div>
    <slot></slot>
  </div>
</template>
<style scoped>
.vz-card {
  @apply tw-border tw-rounded-lg tw-p-6;
}
</style>
<script lang="ts" setup>
defineProps({
  title: { type: String, required: true },
  subtitle: { type: String, default: '' },
})
</script>
