<template>
  <button
    type="button"
    :class="{
      'tw-rounded-lg': !rounded,
      'tw-rounded-full': rounded,
    }"
    class="tw-p-0.5"
  >
    <div class="tw-overflow-hidden tw-flex tw-justify-between">
      <div
        :class="{
          'tw-order-last': buttonType === 'leftSlash',
          'tw-bg-white tw-text-slate-700 tw-h-10': ['rightSlash', 'leftSlash'].includes(buttonType),
          'tw-pl-4 tw-pr-2': buttonType === 'rightSlash',
          'tw-pl-2 tw-pr-4': buttonType === 'leftSlash',
          'tw-rounded-l-full': buttonType === 'rightSlash' && rounded,
          'tw-rounded-r-full': buttonType === 'leftSlash' && rounded,
        }"
        class="tw-relative tw-flex-1 tw-flex tw-items-center tw-my-auto tw-justify-center tw-font-medium"
      >
        <span class="tw-z-10">{{ label }}</span>
        <div
          v-if="['rightSlash', 'leftSlash'].includes(buttonType)"
          :class="{
            '-tw-right-1': buttonType === 'rightSlash',
            '-tw-left-1': buttonType === 'leftSlash',
          }"
          class="tw-absolute tw-bg-white tw-rotate-12 tw-w-4 tw-h-14"
        ></div>
      </div>
      <div
        :class="{
          'tw-bg-white tw-text-slate-700': buttonType === 'default',
          'tw-ml-1': buttonType === 'rightSlash',
          'tw-mr-1': buttonType === 'leftSlash',
        }"
        class="tw-flex tw-w-10 tw-h-10 tw-rounded-r tw-items-center tw-justify-center"
      >
        <i :class="icon" class="tw-text-lg"></i>
      </div>
    </div>
  </button>
</template>
<script lang="ts" setup>
import { PropType } from 'vue'

defineProps({
  label: { type: String, required: true },
  icon: { type: String, required: true },
  rounded: { type: Boolean, default: false },
  buttonType: {
    type: String as PropType<'default' | 'rightSlash' | 'leftSlash'>,
    default: 'default',
  },
})
</script>
