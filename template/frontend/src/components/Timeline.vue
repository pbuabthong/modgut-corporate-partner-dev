<template>
  <div class="-tw-mt-12">
    <Timeline :value="events" layout="horizontal" align="top">
      <template #marker="slotProps">
        <div class="tw-flex tw-flex-col tw-items-center tw-mt-12">
          <div
            :class="slotProps.item.colorClass || 'tw-bg-slate-200'"
            class="tw-w-16 tw-h-16 tw-flex tw-items-center tw-justify-center tw-rounded-full"
          >
            <i :class="slotProps.item.icon" class="tw-text-2xl"></i>
          </div>
          <div class="text-center tw-mt-3">
            <div>{{ slotProps.item.title }}</div>
            <div class="tw-text-slate-500 tw-text-xs">{{ slotProps.item.subtitle }}</div>
          </div>
        </div>
      </template>
    </Timeline>
  </div>
</template>
<script lang="ts" setup>
import { PropType } from 'vue'
import Timeline from 'primevue/timeline'

interface IEvent {
  title: string
  subtitle: string
  icon: string
  colorClass: string
}

defineProps({
  events: { type: Array as PropType<IEvent[]>, required: true },
})
</script>
