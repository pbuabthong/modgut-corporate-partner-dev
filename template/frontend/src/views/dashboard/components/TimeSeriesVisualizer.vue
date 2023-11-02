<template>
  <div>
    <div :id="id" class="tw-w-full"></div>
  </div>
</template>
<script lang="ts" setup>
import { PropType, onMounted } from 'vue'
import Plotly, { Data, RangeSlider } from 'plotly.js-dist-min'
import type { ITimeSeriesVisualizer } from '@/types/dashboard'
import { COLOR_SCHEME_LG, DEFAULT_PLOTLY_CONFIG, DEFAULT_PLOTLY_LAYOUT } from '@/defaults/dashboard'

const props = defineProps({
  id: { type: String, required: true },
  data: { type: Object as PropType<ITimeSeriesVisualizer[]>, required: true },
  range: { type: [] as PropType<[string, string]>, required: true },
})

onMounted(() => {
  const element = document.getElementById(props.id)
  if (!element) return
  // Assign default config to each data
  props.data.forEach((line) => {
    line.type = 'scatter'
    line.mode = 'lines+markers'
    line.fill = 'tozeroy'
  })
  Plotly.newPlot(
    element,
    props.data as Data[],
    {
      margin: { l: -1, r: 0, b: 36, t: 0 },
      font: DEFAULT_PLOTLY_LAYOUT.font,
      colorway: COLOR_SCHEME_LG,
      xaxis: {
        range: props.range,
        rangeselector: {
          buttons: [
            { count: 7, label: 'Weekly', step: 'day', stepmode: 'backward' },
            { count: 1, label: '1m', step: 'month', stepmode: 'backward' },
            { count: 3, label: '3m', step: 'month', stepmode: 'backward' },
            { count: 6, label: '6m', step: 'month', stepmode: 'backward' },
            { count: 1, label: '1y', step: 'year', stepmode: 'backward' },
            { label: 'All', step: 'all' },
          ],
        },
        rangeslider: { range: props.range } as RangeSlider,
        type: 'date',
      },
    },
    DEFAULT_PLOTLY_CONFIG
  )
})
</script>
