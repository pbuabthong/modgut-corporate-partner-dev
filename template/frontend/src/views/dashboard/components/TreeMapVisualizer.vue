<template>
  <div>
    <div :id="id" class="tw-w-full"></div>
  </div>
</template>
<script lang="ts" setup>
import { PropType, onMounted } from 'vue'
import Plotly, { Data } from 'plotly.js-dist-min'

import type { ITreeMapVisualizer } from '@/types/dashboard'
import { DEFAULT_CONFIG } from '@/utils/dashboard'

const props = defineProps({
  id: { type: String, required: true },
  data: { type: Object as PropType<ITreeMapVisualizer>, required: true },
})

onMounted(() => {
  const element = document.getElementById(props.id)
  if (!element) return
  Plotly.newPlot(
    element,
    [
      {
        type: 'treemap',
        ...props.data,
        branchvalues: 'total',
        textinfo: 'label+text+value',
        maxdepth: 2,
      } as Data,
    ],
    {
      margin: { l: 0, r: 0, b: 0, t: 0, pad: 0 },
    },
    DEFAULT_CONFIG
  )
})
</script>
