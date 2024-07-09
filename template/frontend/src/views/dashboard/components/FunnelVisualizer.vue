<template>
  <div>
    <div class="tw-grid tw-grid-cols-12 tw-gap-3">
      <div class="tw-col-span-4">
        <div v-for="(label, i) in data.y" class="tw-flex tw-flex-nowrap tw-truncate tw-py-3">
          <span
            @click="handleClick(label)"
            v-tooltip.right="data.tooltips[i]"
            :class="{ 'c-btn-pri-text tw-cursor-pointer': isInteractable(label) }"
            class="tw-flex tw-items-center"
          >
            {{ label }}
            <i v-if="isInteractable(label)" class="fa-solid fa-eye tw-ml-1"></i>
          </span>
        </div>
      </div>
      <div :id="id" class="tw-w-full tw-col-span-8"></div>
    </div>
  </div>
</template>
<script lang="ts" setup>
import { PropType, onMounted, watch } from 'vue'
import Plotly from 'plotly.js-dist-min'

import type { IFunnelVisualizer } from '@/types/dashboard'
import { DEFAULT_PLOTLY_CONFIG, DEFAULT_PLOTLY_LAYOUT } from '@/defaults/dashboard'

const props = defineProps({
  id: { type: String, required: true },
  data: { type: Object as PropType<IFunnelVisualizer>, required: true },
  interactableLabels: { type: Array as PropType<string[]>, default: [] },
})
const emit = defineEmits(['clickLabel'])

function plot() {
  const element = document.getElementById(props.id)
  if (!element) return
  Plotly.newPlot(
    element,
    [{ type: 'funnel', ...props.data }],
    {
      ...DEFAULT_PLOTLY_LAYOUT,
      xaxis: { fixedrange: true },
      yaxis: { fixedrange: true },
      colorway: ['007771']
    },
    { ...DEFAULT_PLOTLY_CONFIG }
  )
}

function isInteractable(label: string) {
  return props.interactableLabels.includes(label)
}

function handleClick(label: string) {
  if (!isInteractable(label)) return
  emit('clickLabel', label)
}

onMounted(() => plot())
watch(() => props.data, plot, { deep: true })
</script>
