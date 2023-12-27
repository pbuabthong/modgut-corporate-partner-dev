<template>
  <div class="tw-my-12 sm:tw-mx-12">
    <Timeline :value="events" layout="horizontal" align="top" class="-tw-mt-8">
      <template #marker="slotProps">
        <div class="tw-relative tw-flex tw-flex-col tw-px-5 tw-items-center">
          <div
            :class="isActiveEventClass(slotProps.index)"
            class="sm:tw-w-16 sm:tw-h-16 tw-w-12 tw-h-12 tw-flex tw-items-center tw-justify-center tw-rounded-full"
          >
            <i :class="slotProps.item.icon" class="sm:tw-text-2xl tw-text-xl"></i>
          </div>
          <div class="tw-absolute sm:tw-w-48 tw-w-20 sm:tw-top-20 tw-top-16 text-center">
            <div
              v-tooltip.bottom="{ value: t(slotProps.item.title) }"
              class="sm:tw-text-sm tw-text-xs tw-line-clamp-1 tw-cursor-default"
            >
              {{ t(slotProps.item.title) || '&nbsp;' }}
            </div>
            <div class="tw-text-slate-500 tw-text-xs">
              {{ slotProps.item.subtitle || '&nbsp;' }}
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
  return 'tw-bg-slate-200'
}
</script>
