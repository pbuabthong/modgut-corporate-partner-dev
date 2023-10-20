<template>
  <div class="tw-flex tw-items-center tw-justify-center tw-gap-3">
    <div class="tw-text-4xl tw-font-medium">{{ data.all }}</div>
    <div
      v-if="diff !== 0"
      :class="{
        'tw-text-emerald-500': diff > 0,
        'tw-text-red-500': diff < 0,
      }"
      class="tw-flex tw-items-center tw-gap-1"
    >
      <i
        :class="{
          'fa-chevron-up': diff > 0,
          'fa-chevron-down': diff < 0,
        }"
        class="fa-solid fa-xl"
      ></i>
      <span class="tw-text-xl">{{ Math.abs(diff) }}</span>
    </div>
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed } from 'vue'
import { IDifferentVisualizer } from '@/types/dashboard'

const props = defineProps({
  data: { type: Object as PropType<IDifferentVisualizer>, required: true },
})

const diff = computed(() => props.data.all - props.data.previous_month)
</script>
