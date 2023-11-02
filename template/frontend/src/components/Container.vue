<template>
  <div class="tw-bg-white tw-shadow tw-w-full tw-p-6 tw-mb-6">
    <div
      v-if="!notitle"
      :class="{
        'sm:tw-flex-row tw-flex-col': isLightTemplate || haveToggleHeader,
        'tw-justify-between tw-items-center': !isLightTemplate,
      }"
      class="tw-flex sm:tw-justify-between sm:tw-items-center sm:tw-mb-6 tw-mb-5"
    >
      <Header
        :title="title"
        :icon="icon"
        :class="{
          'tw-flex tw-items-center tw-justify-center': isLightTemplate,
          'tw-flex tw-items-start tw-justify-start tw-w-full tw-mb-3': haveToggleHeader,
        }"
      >
        <template #title>
          <slot name="title"></slot>
        </template>
        <template #subtitle>
          <slot name="subtitle"></slot>
        </template>
      </Header>
      <div
        :class="{
          'tw-flex tw-flex-row-reverse sm:tw-mb-0 sm:tw-order-last tw-order-first tw-w-full':
            isLightTemplate || haveToggleHeader,
          'tw-mb-5': isLightTemplate,
          'tw-mb-3': haveToggleHeader,
        }"
      >
        <slot name="headerRight"></slot>
      </div>
    </div>
    <hr v-if="bordered" class="tw-mb-6" />
    <div v-if="type === '2Columns'">
      <div class="tw-grid tw-grid-cols-12">
        <div
          class="sm:tw-col-span-6 tw-col-span-12 sm:tw-mb-0 tw-mb-12 sm:tw-border-r sm:tw-pl-6 sm:tw-pr-12"
        >
          <slot name="left"></slot>
        </div>
        <div class="sm:tw-col-span-6 tw-col-span-12 sm:tw-pl-10">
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
  subTitle: { type: String, default: 'subTitle' },
  type: { type: String as PropType<'2Columns'>, default: '' },
  bordered: { type: Boolean, default: false },
  notitle: { type: Boolean, default: false },
  isLightTemplate: { type: Boolean, default: false },
  haveToggleHeader: { type: Boolean, default: false },
})
</script>
