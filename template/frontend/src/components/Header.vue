<template>
  <div class="tw-flex tw-items-center">
    <div
      :key="icon"
      class="tw-w-14 tw-h-14 tw-bg-slate-200 tw-flex tw-items-center tw-justify-center tw-rounded-full tw-mr-6"
    >
      <i :class="icon" class="tw-text-3xl"></i>
    </div>
    <div>
      <div class="tw-text-2xl tw-font-medium tw-capitalize">{{ title }}</div>
      <div class="tw-text-xs tw-text-slate-700">
        <slot name="subtitle"></slot>
      </div>
    </div>
  </div>
</template>
<script lang="ts" setup>
defineProps({
  icon: { type: String, required: false, default: 'fa-regular fa-circle-question' },
  title: { type: String, required: true, default: 'Title' },
})
</script>
