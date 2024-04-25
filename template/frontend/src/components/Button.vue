<template>
  <button
    :key="icon"
    type="button"
    :disabled="disabled"
    :class="{
      'tw-rounded-lg tw-p-0.5': !rounded && buttonType != 'circle',
      'tw-rounded-full sm:tw-w-auto tw-w-12 sm:tw-h-auto tw-h-12 sm:tw-p-0.5 tw-p-1':
        rounded && !showTextOnSM,
      'tw-rounded-full tw-w-16 tw-h-16 tw-flex tw-items-center tw-text-center tw-justify-center tw-text-white':
        buttonType === 'circle',
      'tw-pr-1': buttonType === 'rightSlash' && rounded,
      'tw-pl-1': buttonType === 'leftSlash' && rounded,
      'tw-rounded-full tw-p-0.5': showTextOnSM,
    }"
  >
    <div class="tw-overflow-hidden tw-flex tw-justify-between">
      <div
        :class="[
          {
            'tw-order-last': ['leftSlash', 'left'].includes(buttonType),
            'tw-bg-white tw-text-slate-700': ['rightSlash', 'leftSlash'].includes(buttonType),
            'tw-pl-4 tw-pr-2': buttonType === 'rightSlash',
            'tw-pl-2 tw-pr-4': buttonType === 'leftSlash',
            'tw-rounded-l-full tw-hidden': buttonType === 'rightSlash' && rounded && !showTextOnSM,
            'tw-rounded-r-full tw-hidden': buttonType === 'leftSlash' && rounded && !showTextOnSM,
            'tw-rounded-l-full tw-pt-1.5 md:tw-pt-0':
              buttonType === 'rightSlash' && rounded && showTextOnSM,
            'tw-rounded-r-full tw-pt-1.5 md:tw-pt-0':
              buttonType === 'leftSlash' && rounded && showTextOnSM,
          },
          ['rightSlash', 'leftSlash'].includes(buttonType) ? heightClass[0] : undefined,
        ]"
        class="tw-relative tw-flex-1 sm:tw-flex tw-items-center tw-my-auto tw-justify-center tw-font-medium"
      >
        <span :class="{ 'tw-mx-3': buttonType === 'default' }" class="tw-z-10">{{ label }}</span>
        <div
          v-if="['rightSlash', 'leftSlash'].includes(buttonType)"
          :class="[
            {
              '-tw-right-1': buttonType === 'rightSlash',
              '-tw-left-1': buttonType === 'leftSlash',
            },
            heightClass[1],
          ]"
          class="tw-absolute tw-bg-white tw-rotate-12 sm:tw-w-4"
        ></div>
      </div>
      <div
        :class="[
          {
            'tw-bg-white tw-text-slate-700': ['default', 'left'].includes(buttonType),
            'tw-ml-1': buttonType === 'rightSlash',
            'tw-mr-1': buttonType === 'leftSlash',
            'tw-rounded-l': buttonType === 'left',
            'tw-rounded-r': buttonType !== 'left',
          },
          heightClass[0],
        ]"
        class="tw-flex tw-w-10 tw-items-center tw-justify-center"
      >
        <span v-if="isLoading" class="tw-flex items-center tw-justify-center">
          <i class="fa-solid fa-circle-notch tw-text-lg tw-animate-spin"></i>
        </span>
        <span v-else class="tw-flex items-center tw-justify-center">
          <i :class="icon" class="tw-text-lg"></i>
        </span>
      </div>
    </div>
  </button>
</template>
<script lang="ts" setup>
import { PropType, computed } from 'vue'

const props = defineProps({
  label: { type: String, required: true },
  icon: { type: String, required: true },
  rounded: { type: Boolean, default: false },
  size: { type: String as PropType<'default' | 'large'>, default: 'default' },
  buttonType: {
    type: String as PropType<'default' | 'left' | 'rightSlash' | 'leftSlash' | 'circle'>,
    default: 'default',
  },
  showTextOnSM: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false },
  isLoading: { type: Boolean, default: false },
})

const heightClass = computed(() => {
  switch (props.size) {
    case 'large':
      return ['tw-h-10', 'tw-h-12']
    default:
      return ['tw-h-8', 'tw-h-10']
  }
})
</script>
