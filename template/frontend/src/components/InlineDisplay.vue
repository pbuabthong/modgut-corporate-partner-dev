<template>
  <div :class="sizeClass.cols" class="tw-grid tw-gap-6 tw-items-center">
    <div class="tw-text-slate-500">{{ title }}</div>
    <div :class="sizeClass.span">
      <slot></slot>
    </div>
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed } from 'vue'

const props = defineProps({
  title: { type: String },
  size: { type: String as PropType<'default' | 'lg' | 'xl'>, default: 'default' },
})

const sizeClass = computed(() => {
  switch (props.size) {
    case 'xl':
      return { cols: 'tw-grid-cols-2', span: 'tw-col-span-1' }
    case 'lg':
      return { cols: 'tw-grid-cols-3', span: 'tw-col-span-2' }
    default:
      return { cols: 'tw-grid-cols-4', span: 'tw-col-span-3' }
  }
})
</script>
