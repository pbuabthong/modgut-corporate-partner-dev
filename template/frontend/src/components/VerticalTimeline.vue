<template>
  <div>
    <Timeline :value="events" class="w-full">
      <template #marker="slotProps">
        <div class="tw-relative tw-flex tw-flex-col tw-px-5 tw-items-center">
          <div
            @click="handleLink(slotProps.index)"
            :class="{
              'tw-border-emerald-700 tw-animate-pulse': isCurrentEvent(slotProps.index),
              'tw-bg-emerald-500 tw-border-emerald-500 tw-text-white': isPassed(slotProps.index),
              'tw-bg-slate-200': !isPassed(slotProps.index),
              'tw-cursor-pointer': slotProps.item.isLink,
            }"
            class="sm:tw-w-10 sm:tw-h-10 tw-w-12 tw-h-12 tw-flex tw-items-center tw-justify-center tw-rounded-full tw-border-4"
          >
            <span v-show="isPassed(slotProps.index)">
              <i class="fa-solid fa-check"></i>
            </span>
          </div>
        </div>
      </template>
      <template #content="slotProps">
        <span
          @click="handleLink(slotProps.index)"
          :class="{ 'tw-cursor-pointer tw-underline': slotProps.item.isLink }"
        >
          {{ t(slotProps.item.title) || '&nbsp;' }}
        </span>
        <div class="tw-text-slate-500 tw-text-xs">
          {{ t(slotProps.item.subtitle) || '&nbsp;' }}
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
  currentIndex: { type: Number, default: -1 },
})
const emit = defineEmits(['click'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

function isPassed(index: number) {
  return props.passedEvents.includes(index)
}

function isCurrentEvent(index: number) {
  return props.currentIndex === index
}

function handleLink(index: number) {
  if (!props.events[index].isLink) return
  emit('click', index)
}
</script>
