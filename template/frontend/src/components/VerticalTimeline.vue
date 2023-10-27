<template>
  <div>
    <Timeline :value="events" class="w-full">
      <template #marker="slotProps">
        <div class="tw-relative tw-flex tw-flex-col tw-px-5 tw-items-center">
          <div
            :class="{
              'tw-border-emerald-700 tw-animate-pulse': isCurrentEvent(slotProps.index),
              'tw-bg-emerald-500 tw-border-emerald-500 tw-text-white': isPassedEvent(
                slotProps.index
              ),
              'tw-bg-slate-200': !isPassedEvent(slotProps.index),
            }"
            class="sm:tw-w-10 sm:tw-h-10 tw-w-12 tw-h-12 tw-flex tw-items-center tw-justify-center tw-rounded-full tw-border-4"
          >
            <i v-if="isPassedEvent(slotProps.index)" class="fa-solid fa-check"></i>
          </div>
        </div>
      </template>
      <template #content="slotProps">
        {{ t(slotProps.item.title) || '&nbsp;' }}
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
  passedIndexes: { type: Array as PropType<number[]>, default: [] },
  currentIndex: { type: Number, default: -1 },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

function isPassedEvent(index: number) {
  return props.passedIndexes.includes(index)
}

function isCurrentEvent(index: number) {
  return props.currentIndex === index
}
</script>
