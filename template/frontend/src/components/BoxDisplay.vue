<template>
  <table
    class="tw-font-medium tw-table-auto tw-border-separate tw-border-spacing-y-3 tw-border-spacing-x-5 tw-bg-red-100 tw-rounded-lg tw-p-1"
  >
    <tbody>
      <tr v-for="value in data" :style="linebreak ? { width: width } : undefined">
        <td
          class="tw-text-left sm:tw-whitespace-nowrap tw-text-slate-500 tw-align-top"
          :class="{ 'tw-min-w-[6rem]': linebreak, 'tw-w-[6rem]': !width }"
        >
          {{ value[0] }}:
        </td>
        <td class="tw-w-full">
          {{ value[1] }}
        </td>
      </tr>
    </tbody>
  </table>
</template>

<script lang="ts" setup>
import { PropType } from 'vue'

defineProps({
  data: { type: Array as PropType<string[][]>, required: true },
  linebreak: { type: Boolean, default: false },
  width: { type: String },
})
</script>
