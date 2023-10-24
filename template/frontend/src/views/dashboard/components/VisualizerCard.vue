<template>
  <div class="vz-card tw-flex tw-flex-col tw-justify-center">
    <div class="tw-text-center tw-mb-6">
      <div
        :class="{
          'tw-text-sm tw-mb-1': size === 'sm',
          'tw-text-base tw-mb-1': size === 'md',
          'tw-text-2xl tw-mb-2': size === 'lg',
        }"
        class="tw-font-medium"
      >
        {{ title }}
      </div>
      <div v-if="subtitle" class="tw-text-xs tw-text-slate-500">({{ subtitle }})</div>
    </div>
    <slot></slot>
  </div>
</template>
<style scoped>
.vz-card {
  @apply tw-border tw-rounded-lg tw-p-6;
}
</style>
<script lang="ts" setup>
import { PropType } from 'vue'

defineProps({
  title: { type: String, required: true },
  subtitle: { type: String, default: '' },
  size: { type: String as PropType<'sm' | 'md' | 'lg'>, default: 'md' },
})
</script>
