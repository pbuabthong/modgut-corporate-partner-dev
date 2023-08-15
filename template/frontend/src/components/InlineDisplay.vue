<template>
  <div class="tw-grid tw-grid-cols-4 tw-gap-6 tw-items-center">
    <div class="tw-text-slate-500">{{ title }}</div>
    <div class="tw-col-span-3">
      <slot></slot>
    </div>
  </div>
</template>
<script lang="ts" setup>
defineProps({
  title: { type: String },
})
</script>
