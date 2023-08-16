<template>
  <div class="tw-bg-white tw-shadow tw-w-full tw-p-6 tw-mb-6">
    <div class="tw-grid tw-grid-cols-12 tw-items-center tw-mb-6">
      <div class="tw-col-span-full tw-flex tw-items-center">
        <div class="tw-w-14 tw-h-14 tw-bg-slate-200 tw-flex tw-items-center tw-justify-center tw-rounded-full tw-mr-6">
          <i :class="icon" class="tw-text-3xl"></i>
        </div>
        <div>
          <div class="tw-text-2xl tw-font-medium">{{ title }}</div>
          <slot name="subtitle" class="tw-text-xs tw-text-slate-500"></slot>
        </div>
      </div>
      <div></div>
    </div>
    <div v-if="type === '2Columns'" class="tw-grid tw-grid-cols-12 tw-gap-6">
      <div class="tw-col-span-6">
        <slot name="left"></slot>
      </div>
      <div class="tw-col-span-6">
        <slot name="right"></slot>
      </div>
    </div>
    <template v-else>
      <slot></slot>
    </template>
  </div>
</template>
<script lang="ts" setup>
defineProps({
  icon: { type: String, required: false, default: 'fa-regular fa-circle-question' },
  title: { type: String, required: true, default: 'Title' },
  subtitle: { type: String, required: false, default: '' }, 
  type: { type: String },
})
</script>
