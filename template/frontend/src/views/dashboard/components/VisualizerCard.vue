<template>
  <div class="vz-card">
    <div class="tw-text-base tw-text-center tw-font-medium tw-mb-6">{{ title }}</div>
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
})
</script>
