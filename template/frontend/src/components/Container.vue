<template>
  <div class="tw-bg-white tw-shadow tw-w-full tw-p-6 tw-mb-6">
    <div
      v-if="!notitle"
      :class="{
        'sm:tw-flex-row tw-flex-col': isLightTemplate || haveToggleHeader,
        'tw-justify-between tw-items-center': !isLightTemplate,
        'tw-mb-0': collapse,
        'sm:tw-mb-6 tw-mb-5': !collapse,
        'tw-cursor-pointer': canCollapse,
        'tw-flex-col md:tw-flex-row tw-gap-3': responsiveHeader
      }"
      class="tw-flex sm:tw-justify-between sm:tw-items-center"
      @click="toggleCollapse"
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
        <div class="tw-flex tw-justify-center tw-items-center tw-gap-3">
          <slot name="headerRight"></slot>
          <div v-if="canCollapse">
            <div v-if="collapse"><i class="fa-solid tw-text-2xl tw-text-emerald-800 fa-circle-chevron-up"></i></div>
            <div v-else><i class="fa-solid tw-text-2xl tw-text-emerald-800 fa-circle-chevron-down"></i></div>
          </div>
        </div>
      </div>
    </div>
    <hr v-if="bordered && !collapse" class="tw-mb-6" />
    <div v-if="type === '2Columns' && !collapse">
      <slot name="top"></slot>
      <div class="tw-grid tw-grid-cols-12">
        <div
          :class='{
            "lg:tw-col-span-6 tw-col-span-12 lg:tw-mb-0 tw-mb-5 lg:tw-border-r lg:tw-pb-0 tw-pb-5 tw-border-b lg:tw-border-b-0 lg:tw-pl-6 lg:tw-pr-12": mdColumn,
            "sm:tw-col-span-6 tw-col-span-12 sm:tw-mb-0 tw-mb-12 sm:tw-border-r sm:tw-pl-6 sm:tw-pr-12": !mdColumn,
          }'
        >
          <slot name="left"></slot>
        </div>
        <div 
        :class='{
            "lg:tw-col-span-6 tw-col-span-12 lg:tw-pl-10": mdColumn,
            "sm:tw-col-span-6 tw-col-span-12 sm:tw-pl-10": !mdColumn,
          }'
        >
          <slot name="right"></slot>
        </div>
      </div>
      <slot name="bottom"></slot>
    </div>
    <template v-if="!collapse">
      <slot></slot>
    </template>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue';
import Header from './Header.vue'

const props = defineProps({
  icon: { type: String },
  title: { type: String, default: 'Title' },
  subTitle: { type: String, default: 'subTitle' },
  type: { type: String, default: '' },
  bordered: { type: Boolean, default: false },
  notitle: { type: Boolean, default: false },
  isLightTemplate: { type: Boolean, default: false },
  haveToggleHeader: { type: Boolean, default: false },
  mdColumn: { type: Boolean, default: false },
  responsiveHeader: { type: Boolean, default: false },
  canCollapse: {type: Boolean, default: false}
})

// Collapse Container
const collapse = ref(props.canCollapse)
const toggleCollapse = () => {
  if (props.canCollapse) collapse.value = !collapse.value
}
</script>
