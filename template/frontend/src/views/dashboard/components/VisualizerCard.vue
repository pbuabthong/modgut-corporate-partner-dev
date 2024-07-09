<template>
  <div class="vz-card tw-flex tw-flex-col">
    <div class="tw-text-center tw-mb-6">
      <div class="tw-grid tw-grid-cols-12">
        <div class="tw-text-left">
          <button
            v-if="showPrevious"
            @click="emit('previous')"
            class="c-btn-slate-light c-btn-square tw-rounded-lg tw-shadow"
          >
            <i class="fa-solid fa-chevron-left"></i>
          </button>
        </div>
        <div
          :class="{
            'tw-text-sm tw-mb-1': size === 'sm',
            'tw-text-base tw-mb-1': size === 'md',
            'tw-text-2xl tw-mb-2': size === 'lg',
            'tw-col-span-12': !showPrevious,
            'tw-col-span-10': showPrevious,
          }"
          class="tw-font-medium"
        >
          {{ title }}
        </div>
        <div></div>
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
  showPrevious: { type: Boolean, default: false },
})
const emit = defineEmits(['previous'])
</script>
