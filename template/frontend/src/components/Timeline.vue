<template>
  <div>
    <Timeline :value="events" layout="horizontal" align="top" class="-tw-mt-8">
      <template #marker="slotProps">
        <div class="tw-relative tw-flex tw-flex-col lg:tw-px-5 tw-px-3 tw-items-center">
          <div
            @click="handleLink(slotProps.index)"
            :class="{
              'tw-border-emerald-500 tw-animate-pulse': isCurrentEvent(slotProps.index),
              'tw-bg-emerald-500 tw-border-emerald-500 tw-text-white': isPassed(slotProps.index),
              'tw-bg-amber-500 tw-border-amber-500 tw-text-white': isHighlighted(slotProps.index),
              'tw-bg-slate-200 tw-border-slate-200':
                !dark && !isPassed(slotProps.index) && !isCurrentEvent(slotProps.index),
              'tw-bg-slate-500 tw-border-slate-500':
                dark && !isPassed(slotProps.index) && !isCurrentEvent(slotProps.index),
            }"
            class="sm:tw-w-16 sm:tw-h-16 tw-w-12 tw-h-12 tw-flex tw-items-center tw-justify-center tw-rounded-full tw-border-4 tw-cursor-pointer"
          >
            <i :class="slotProps.item.icon" class="sm:tw-text-2xl tw-text-xl"></i>
          </div>
          <div class="tw-absolute tw-w-40 lg:tw-w-44 sm:tw-top-20 tw-top-16 text-center">
            <div
              @click="handleLink(slotProps.index)"
              v-tooltip.bottom="{ value: slotProps.item.title }"
              class="sm:tw-text-sm tw-text-xs tw-cursor-pointer tw-text-pretty lg:tw-line-clamp-1"
            >
              {{ slotProps.item.title || '&nbsp;' }}
            </div>
            <div class="tw-text-slate-500 tw-text-xs">
              {{ slotProps.item.subtitle || '&nbsp;' }}
            </div>
          </div>
        </div>
      </template>
      <template #connector="slotProps">
        <div
          class="tw-w-full tw-flex tw-flex-col tw-items-center tw-justify-start tw-gap-1 -tw-mt-6"
        >
          <div class="lg:tw-text-sm tw-text-xs">{{ lineLabels[slotProps.index] || '&nbsp;' }}</div>
          <div class="tw-bg-slate-300 tw-h-0.5 tw-w-full tw-rounded-full">&nbsp;</div>
        </div>
      </template>
    </Timeline>
  </div>
</template>
<script lang="ts" setup>
import { PropType } from 'vue'

import Timeline from 'primevue/timeline'

import { ITimelineEvent } from '@/types'

const props = defineProps({
  events: { type: Array as PropType<ITimelineEvent[]>, required: true },
  passedEvents: { type: Array as PropType<number[]>, default: [] },
  highlightEvents: { type: Array as PropType<number[]>, default: [] },
  lineLabels: { type: Array as PropType<string[]>, default: [] },
  currentIndex: { type: Number, default: -1 },
  checkOnPassed: { type: Boolean, default: false },
  dark: { type: Boolean, default: false },
})
const emit = defineEmits(['click'])

function isPassed(index: number) {
  return props.passedEvents.includes(index)
}

function isCurrentEvent(index: number) {
  return props.currentIndex === index
}

function isHighlighted(index: number) {
  return props.highlightEvents.includes(index)
}

function handleLink(index: number) {
  if (!props.events[index].isLink) return
  emit('click', index)
}
</script>
