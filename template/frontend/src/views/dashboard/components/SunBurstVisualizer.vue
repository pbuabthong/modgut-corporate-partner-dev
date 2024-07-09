<template>
  <div>
    <div :id="id" class="tw-w-full"></div>
  </div>
</template>
<script lang="ts" setup>
import { PropType, watch, onMounted } from 'vue'
import Plotly from 'plotly.js-dist-min'

import type { ISunBurstVisualizer } from '@/types/dashboard'
import { COLOR_SCHEME_SM, DEFAULT_PLOTLY_CONFIG, DEFAULT_PLOTLY_LAYOUT } from '@/defaults/dashboard'

const props = defineProps({
  id: { type: String, required: true },
  data: { type: Object as PropType<ISunBurstVisualizer>, required: true },
})

function plot() {
  const element = document.getElementById(props.id)
  if (!element) return
  Plotly.newPlot(
    element,
    [
      {
        type: 'sunburst',
        ...props.data,
        branchvalues: 'total',
      },
    ],
    {
      ...DEFAULT_PLOTLY_LAYOUT,
      colorway: COLOR_SCHEME_SM,
    },
    DEFAULT_PLOTLY_CONFIG
  )
}

onMounted(() => plot())
watch(() => props.data, plot, { deep: true })
</script>
