<template>
  <div>
    <div :id="id" class="tw-w-full tw-h-full"></div>
  </div>
</template>
<script lang="ts" setup>
import { PropType, watch, onMounted } from 'vue'
import Plotly, { Data } from 'plotly.js-dist-min'

import type { IBarVisualizer } from '@/types/dashboard'
import { COLOR_SCHEME_LG, DEFAULT_PLOTLY_CONFIG, DEFAULT_PLOTLY_LAYOUT } from '@/defaults/dashboard'

const props = defineProps({
  id: { type: String, required: true },
  data: { type: Object as PropType<IBarVisualizer>, required: true },
})

function plot() {
  const element = document.getElementById(props.id)
  if (!element) return
  Plotly.newPlot(
    element,
    [
      {
        x: props.data.x,
        y: props.data.y,
        text: props.data.y.map((y) => y.toString()),
        type: 'bar',
      } as Data,
    ],
    {
      ...DEFAULT_PLOTLY_LAYOUT,
      margin: { l: 0, r: 0, b: 18, t: 0 },
      colorway: COLOR_SCHEME_LG,
    },
    {
      ...DEFAULT_PLOTLY_CONFIG,
      staticPlot: true
    }
  )
}

onMounted(() => plot())
watch(() => props.data, plot, { deep: true })
</script>
