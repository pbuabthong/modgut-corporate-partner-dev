<template>
  <div class="tw-bg-white tw-shadow tw-w-full tw-p-6 tw-mb-6">
    <div v-if="!notitle" class="tw-flex tw-justify-between tw-items-center tw-mb-6">
      <Header :title="title" :icon="icon">
        <template #title>
          <slot name="title"></slot>
        </template>
        <template #subtitle>
          <slot name="subtitle"></slot>
        </template>
      </Header>
      <div>
        <slot name="headerRight"></slot>
      </div>
    </div>
    <hr v-if="bordered" class="tw-mb-6" />
    <div v-if="type === '2Columns'">
      <div class="tw-grid tw-grid-cols-12">
        <div class="sm:tw-col-span-6 tw-col-span-12 sm:tw-border-r sm:tw-pl-6">
          <slot name="left"></slot>
        </div>
        <div class="sm:tw-col-span-6 tw-col-span-12 sm:tw-pl-10 ">
          <slot name="right"></slot>
        </div>
      </div>
      <slot name="bottom"></slot>
    </div>
    <template v-else>
      <slot></slot>
    </template>
  </div>
</template>
<script lang="ts" setup>
import { PropType } from 'vue'
import Header from './Header.vue'

defineProps({
  icon: { type: String },
  title: { type: String, default: 'Title' },
  type: { type: String as PropType<'2Columns'>, default: '' },
  bordered: { type: Boolean, default: false },
  notitle: { type: Boolean, default: false },
})
</script>
