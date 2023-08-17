<template>
  <div class="tw-bg-white tw-shadow tw-w-full tw-p-6 tw-mb-6">
    <div class="tw-grid tw-grid-cols-12 tw-items-center tw-mb-6">
      <Header :title="title" :icon="icon" class="tw-col-span-full">
        <template #subtitle>
          <slot name="subtitle"></slot>
        </template>
      </Header>
      <slot name="headerRight"></slot>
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
import Header from './Header.vue'

defineProps({
  icon: { type: String, required: false, default: 'fa-regular fa-circle-question' },
  title: { type: String, required: true, default: 'Title' },
  type: { type: String },
})
</script>
