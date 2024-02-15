<template>
  <button
    :class="buttonClass || 'c-btn-slate-light'"
    class="c-btn-rect tw-p-2 tw-flex tw-gap-2 tw-justify-center tw-items-center tw-rounded-lg tw-shadow tw-text-left"
    v-tooltip.top="tooltip"
  >
    <div class="tw-flex">
      <i :class="icon"></i>
      <i v-if="superscript" :class="superscript" class="tw-text-xs tw-ml-0.5"></i>
    </div>
    <div v-if="label" :class="labelClass" class="tw-hidden 2xl:tw-flex tw-whitespace-nowrap tw-font-medium">
      {{ label }}
    </div>
  </button>
</template>
<script lang="ts" setup>
import { PropType } from 'vue'

defineProps({
  icon: { type: String },
  superscript: { type: String },
  label: { type: String },
  type: { type: String as PropType<'default' | 'dark'>, default: 'default' },
  tooltip: { type: String },
  buttonClass: { type: String },
  labelClass: { type: String },
})
</script>
