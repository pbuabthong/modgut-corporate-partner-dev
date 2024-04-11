<template>
  <div class="tw-flex tw-font-medium tw-items-center tw-justify-center">
    <div
      :class="{ 'tw-flex-col tw-min-w-[16rem]': linebreak }"
      class="tw-bg-red-100 tw-p-5 tw-rounded-lg tw-flex tw-gap-y-3 tw-max-w-10"
    >
      <div v-for="value in data" class="tw-flex tw-items-start">
        <div
          :style="linebreak ? { width: width } : undefined"
          :class="{ 'tw-min-w-[6rem]': linebreak, 'tw-w-[6rem]': !width }"
          class="tw-whitespace-nowrap"
        >
          {{ value[0] }}:
        </div>
        <div :class="data[0][0].length > 10 ? 'tw-pl-6' : 'tw-pl-0'">
          {{ value[1] }}
        </div>
      </div>
    </div>
  </div>
</template>

<script lang="ts" setup>
import { PropType } from 'vue'

defineProps({
  data: { type: Array as PropType<string[][]>, required: true },
  linebreak: { type: Boolean, default: false },
  width: { type: String },
})
</script>
