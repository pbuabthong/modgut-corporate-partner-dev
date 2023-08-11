<template>
  <div class="tw-bg-white tw-shadow tw-w-full tw-p-6">
    <div class="tw-grid tw-grid-cols-12 tw-items-center tw-mb-6">
      <div class="tw-col-span-full tw-flex tw-items-center">
        <i :class="icon" class="tw-text-6xl tw-mr-6"></i>
        <div class="tw-text-2xl tw-font-medium">{{ title }}</div>
      </div>
      <div></div>
    </div>
    <slot></slot>
  </div>
</template>
<script lang="ts" setup>
defineProps({
  icon: { type: String, required: false, default: 'fa-regular fa-circle-question' },
  title: { type: String, required: true, default: 'Title' },
})
</script>
