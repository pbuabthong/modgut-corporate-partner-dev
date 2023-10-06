<template>
  <div class="tw-flex tw-items-center tw-mb-2">
    <div
      v-if="icon"
      :key="icon"
      class="sm:tw-w-14 sm:tw-h-14 tw-w-12 tw-h-12 tw-bg-slate-200 tw-flex tw-items-center tw-justify-center tw-rounded-full tw-mr-6"
    >
      <i :class="icon" class="sm:tw-text-3xl tw-text-2xl"></i>
    </div>
    <div>
      <slot name="title">
        <div class="tw-text-2xl tw-font-medium tw-capitalize">{{ title }}</div>
      </slot>
      <div class="tw-text-xs tw-text-slate-700">
        <slot name="subtitle"></slot>
      </div>
    </div>
  </div>
</template>
<script lang="ts" setup>
defineProps({
  icon: { type: String },
  title: { type: String, required: true, default: 'Title' },
})
</script>
