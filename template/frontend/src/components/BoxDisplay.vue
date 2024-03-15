<template>
  <div class="tw-flex tw-font-medium tw-items-center tw-justify-center">
    <div
      :class="{ 'tw-flex-col tw-min-w-[16rem]': linebreak }"
      class="tw-bg-red-100 tw-p-4 tw-rounded-lg tw-flex tw-gap-x-6 tw-gap-y-1"
    >
      <div v-for="value in data" class="tw-flex tw-items-end">
        <div
          :style="linebreak ? { width: width } : undefined"
          :class="{ 'tw-min-w-[6rem]': linebreak, 'tw-w-[6rem]': !width }"
          class="tw-mr-3"
        >
          {{ value[0] }}:
        </div>
        {{ value[1] }}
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
