<template>
  <div>
    <div
      v-if="!disabled"
      @click="toggle"
      :class="size === 'small' ? 'tw-min-w-[3rem]' : 'tw-min-w-[6rem]'"
      class="tw-relative tw-flex tw-items-center tw-justify-evenly tw-rounded-full tw-bg-slate-300 tw-text-white tw-font-medium tw-cursor-pointer tw-p-3 tw-text-xs"
    >
      <div v-if="size !== 'small'" class="tw-px-2">{{ convertToAPATitleCase(offLabel) }}</div>
      <div v-if="size !== 'small'" class="tw-px-2">{{ convertToAPATitleCase(onLabel) }}</div>
      <div
        :class="{
          'tw-translate-x-1/2 tw-bg-pri-800 tw-text-white': isOn,
          'tw-left-1 tw-bg-white tw-text-slate-400': !isOn,
          'tw-ml-2': isOn && size !== 'small',
          'tw-min-w-[2rem] tw-min-h-[2rem] tw-px-3 tw-py-1': size !== 'small',
          'tw-min-w-[1.25rem] tw-min-h-[1.25rem]': size === 'small',
        }"
        class="tw-absolute tw-rounded-full tw-flex tw-items-center tw-justify-center tw-font-medium tw-text-xs tw-duration-500 tw-shadow tw-capitalize"
      >
        <template v-if="size !== 'small'">{{ convertToAPATitleCase(currentLabel) }}</template>
      </div>
    </div>
    <div
      v-else
      :class="[{ 'tw-text-emerald-500 tw-bg-emerald-100': isOn }, !isOn && disabledOffColor]"
      class="tw-py-2 sm:tw-px-8 tw-px-5 tw-flex tw-justify-center tw-item-center tw-rounded-full tw-font-medium tw-text-xs tw-capitalize tw-shadow"
    >
      <span class="tw-hidden lg:tw-inline tw-pr-1">{{ t(disabledLabel) }}:</span>
      <span class="tw-flex">
        {{ convertToAPATitleCase(currentLabel) }}
        <span :key="isOn.toString()"
          ><i
            class="fa-solid tw-pl-2"
            :class="{
              'fa-circle-check': isOn,
              'fa-circle-xmark': !isOn,
            }"
          ></i>
        </span>
      </span>
    </div>
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed } from 'vue'

import { convertToAPATitleCase } from '@/utils/string'

const props = defineProps({
  modelValue: {
    type: [Boolean, String, null] as PropType<boolean | string | null>,
    required: true,
    default: false,
  },
  onLabel: { type: String, default: 'ON' },
  offLabel: { type: String, default: 'OFF' },
  onValue: { type: Boolean as PropType<boolean | string>, default: true },
  offValue: { type: Boolean as PropType<boolean | string>, default: false },
  disabled: { type: Boolean, default: false },
  disabledLabel: { type: String, default: 'title.status' },
  disabledOffColor: { type: String, default: 'tw-text-rose-500 tw-bg-rose-100' },
  requiredConfirmation: { type: Boolean, default: false },
  size: { type: String as PropType<'small' | 'default'>, default: 'default' },
})
const emit = defineEmits(['update:modelValue', 'askConfirmation'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const isOn = computed(() => props.modelValue === props.onValue)
const currentLabel = computed(() => (isOn.value ? props.onLabel : props.offLabel))

function toggle() {
  // Do not toggle if the switch is disabled
  if (props.disabled) return
  // Ask for confirmation if required
  if (props.requiredConfirmation)
    return emit('askConfirmation', {
      onValue: props.onValue,
      offValue: props.offValue,
      modelValue: props.modelValue,
    })
  // Toggle the switch
  if (props.modelValue === props.onValue) emit('update:modelValue', props.offValue)
  else emit('update:modelValue', props.onValue)
}
</script>
