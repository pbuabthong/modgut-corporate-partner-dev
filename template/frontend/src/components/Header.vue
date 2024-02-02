<template>
  <div class="tw-flex tw-justify-between">
    <div class="tw-flex tw-items-center tw-mb-2">
      <div
        v-if="icon"
        :key="icon"
        class="sm:tw-w-14 tw-w-6 tw-h-14 sm:tw-bg-slate-200 tw-flex tw-items-center tw-justify-center tw-rounded-full sm:tw-mr-6 tw-mr-4 sm:tw-ml-0 tw-ml-1"
      >
        <i :class="icon" class="tw-text-3xl"></i>
      </div>
      <div>
        <div>
          <slot name="title">
            <div class="sm:tw-text-2xl tw-text-xl tw-font-medium tw-mt-1 tc-apa">
              {{ convertToAPATitleCase(title) }}
            </div>
          </slot>
          <div class="tw-text-xs tw-text-slate-700">
            <slot name="subtitle"></slot>
          </div>
        </div>
      </div>
    </div>
    <div class="tw-flex tw-justify-end">
      <slot name="right"></slot>
    </div>
  </div>
</template>
<script lang="ts" setup>
import { convertToAPATitleCase } from '@/utils/string'

defineProps({
  icon: { type: String },
  title: { type: String, required: true, default: 'Title' },
})
</script>
