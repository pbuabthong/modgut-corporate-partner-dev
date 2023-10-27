<template>
  <div>
    <Timeline :value="events" class="w-full">
      <template #marker="slotProps">
        <div class="tw-relative tw-flex tw-flex-col tw-px-5 tw-items-center">
          <div
            :class="isActiveEventClass(slotProps.index)"
            class="sm:tw-w-10 sm:tw-h-10 tw-w-12 tw-h-12 tw-flex tw-items-center tw-justify-center tw-rounded-full"
          >
            <i v-if="isActiveEvent(slotProps.index)" class="fa-solid fa-check"></i>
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

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const props = defineProps({
  events: { type: Array as PropType<ITimelineEvent[]>, required: true },
  currentIndex: { type: Number, default: -1 },
})

function isActiveEvent(index: number) {
  return index <= props.currentIndex
}

function isActiveEventClass(index: number) {
  if (index <= props.currentIndex) return 'tw-bg-emerald-500 tw-text-white'
  if (props.events[index].colorClass) return props.events[index].colorClass
  return 'tw-bg-slate-200'
}
</script>
