<template>
  <div>
    <div ref="plotElement" :id="id" class="tw-w-full"></div>
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed, ref, watch, onMounted } from 'vue'
import Plotly, { Data, RangeSlider, Layout, Config } from 'plotly.js-dist-min'
import type { ITimeSeriesVisualizer } from '@/types/dashboard'
import { DEFAULT_PLOTLY_CONFIG, DEFAULT_PLOTLY_LAYOUT } from '@/defaults/dashboard'

const props = defineProps({
  id: { type: String, required: true },
  data: { type: Object as PropType<ITimeSeriesVisualizer[]>, required: true },
  range: { type: Array as PropType<string[]>, required: true },
})

const plotElement = ref<HTMLDivElement>()

const plotAttributes = computed(() => {
  const attributes = {
    element: undefined as HTMLDivElement | undefined,
    data: [] as Data[],
    layout: {} as Layout,
    config: {} as Config,
  }
  const element = plotElement.value
  props.data.forEach((line) => {
    line.type = 'scatter'
    line.mode = 'lines+markers'
    line.fill = 'tozeroy'
  })
  attributes.element = element
  attributes.data = props.data as Data[]
  attributes.layout = {
    margin: { l: -1, r: 0, b: 36, t: 0 },
    font: DEFAULT_PLOTLY_LAYOUT.font,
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
  } as Layout
  attributes.config = DEFAULT_PLOTLY_CONFIG
  return attributes
})

watch(
  () => props.data,
  () => {
    if (!plotAttributes.value.element) return
    Plotly.react(
      plotAttributes.value.element,
      plotAttributes.value.data,
      plotAttributes.value.layout,
      plotAttributes.value.config
    )
  }
)

function plot() {
  if (!plotAttributes.value.element) return
  Plotly.newPlot(
    plotAttributes.value.element,
    plotAttributes.value.data,
    plotAttributes.value.layout,
    plotAttributes.value.config
  )
}

onMounted(() => plot())
watch(() => props.data, plot, { deep: true })
</script>
