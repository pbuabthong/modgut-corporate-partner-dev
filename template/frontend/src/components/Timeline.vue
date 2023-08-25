<template>
  <div class="tw-mb-12 tw-mx-12">
    <Timeline :value="events" layout="horizontal" align="top" class="-tw-mt-8">
      <template #marker="slotProps">
        <div class="tw-relative tw-flex tw-flex-col tw-items-center">
          <div
            :class="isActiveEventClass(slotProps.index)"
            class="tw-w-16 tw-h-16 tw-flex tw-items-center tw-justify-center tw-rounded-full"
          >
            <i :class="slotProps.item.icon" class="tw-text-2xl"></i>
          </div>
          <div class="tw-absolute tw-w-48 -tw-bottom-12 text-center">
            <div class="">{{ t(slotProps.item.title) || '&nbsp;' }}</div>
            <div class="tw-text-slate-500 tw-text-xs">
              {{ t(slotProps.item.subtitle) || '&nbsp;' }}
            </div>
          </div>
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

function isActiveEventClass(index: number) {
  if (index <= props.currentIndex) return 'tw-bg-emerald-500 tw-text-white'
  if (props.events[index].colorClass) return props.events[index].colorClass
  return 'tw-bg-slate-200'
}
</script>
