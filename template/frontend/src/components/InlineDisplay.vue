<template>
  <div :class="sizeClass.cols" class="tw-grid tw-gap-6 tw-items-center">
    <div class="tw-text-slate-500">{{ title }}</div>
    <div :class="sizeClass.span">
      <slot></slot>
      <div v-if="emptyMessage" class="tw-text-slate-500 tw-text-center">
        {{ displayingEmptyMessage }}
      </div>
    </div>
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed } from 'vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const props = defineProps({
  title: { type: String },
  size: { type: String as PropType<'default' | 'custom' | 'lg' | 'xl'>, default: 'default' },
  emptyMessage: { type: [Boolean, String], default: false },
})

const sizeClass = computed(() => {
  switch (props.size) {
    case 'xl':
      return { cols: 'tw-grid-cols-2', span: 'tw-col-span-1' }
    case 'lg':
      return { cols: 'sm:tw-grid-cols-3 tw-grid-cols-2', span: 'sm:tw-col-span-2 tw-col-span-1' }
    case 'custom':
      return { cols: 'sm:tw-grid-cols-12 tw-grid-cols-12', span: 'sm:tw-col-span-10 tw-col-span-10' }
    default:
      return { cols: 'sm:tw-grid-cols-4 tw-grid-cols-2', span: 'sm:tw-col-span-3 tw-col-span-1' }
  }
})

const displayingEmptyMessage = computed(() => {
  if (props.emptyMessage === true) return t('empty.default')
  else if (props.emptyMessage) return props.emptyMessage
  else return ''
})
</script>
