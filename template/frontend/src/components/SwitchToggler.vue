<template>
  <div
    @click="toggle"
    class="tw-relative tw-min-w-[6rem] tw-flex tw-items-center tw-justify-evenly tw-rounded-full tw-bg-slate-300 tw-text-white tw-font-medium tw-cursor-pointer tw-p-3 tw-text-xs"
  >
    <div class="tw-px-2 tw-capitalize">{{ offLabel }}</div>
    <div class="tw-px-2 tw-capitalize">{{ onLabel }}</div>
    <div
      :class="{
        'tw-translate-x-1/2 tw-ml-1 tw-bg-pri-800 tw-text-white': isOn,
        'tw-left-1 tw-bg-white tw-text-slate-400': !isOn,
      }"
      class="tw-absolute tw-min-w-[2rem] tw-min-h-[2rem] tw-px-3 tw-py-1 tw-rounded-full tw-flex tw-items-center tw-justify-center tw-font-medium tw-text-xs tw-duration-500 tw-shadow tw-capitalize"
    >
      {{ currentLabel }}
    </div>
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed } from 'vue'

const props = defineProps({
  modelValue: { type: Boolean as PropType<boolean | string>, required: true, default: false },
  onLabel: { type: String, default: 'ON' },
  offLabel: { type: String, default: 'OFF' },
  onValue: { type: Boolean as PropType<boolean | string>, default: true },
  offValue: { type: Boolean as PropType<boolean | string>, default: false },
})
const emit = defineEmits(['update:modelValue'])

const isOn = computed(() => props.modelValue === props.onValue)
const currentLabel = computed(() => (isOn.value ? props.onLabel : props.offLabel))

function toggle() {
  if (props.modelValue === props.onValue) emit('update:modelValue', props.offValue)
  else emit('update:modelValue', props.onValue)
}
</script>
