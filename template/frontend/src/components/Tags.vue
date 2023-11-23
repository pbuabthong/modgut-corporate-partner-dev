<template>
  <div class="tw-flex tw-flex-wrap tw-gap-1">
    <template v-if="texts.length">
      <template v-for="(text, index) in texts">
        <button
          @click="handleInteract($event, text, index)"
          v-tooltip.bottom="{
            value: t('template', { th: 'คลิกเพื่อลบ', en: 'Click to remove' }),
            disabled: !interactable || overlayMenu,
          }"
          :class="{
            'hover:tw-bg-slate-200 active:tw-scale-95': interactable,
            'tw-cursor-default': !interactable,
            'tw-hidden': typeof text !== 'string',
          }"
          :style="tagMaxWidthStyle"
          class="tw-relative tw-px-4 tw-py-1 tw-rounded-full tw-duration-150 tw-bg-tri-100 tw-flex tw-gap-2 tw-items-center tw-flex-nowrap"
        >
          <span class="tw-truncate tw-flex-grow">{{ text }}</span>
          <template v-if="interactable">
            <span v-if="overlayMenu" aria-haspopup="true" aria-controls="overlay-menu">
              <i class="fa-solid fa-circle-chevron-down tw-text-slate-500"></i>
            </span>
            <span v-else>
              <i class="fa-solid fa-xmark fa-xs tw-text-slate-500"></i>
            </span>
          </template>
        </button>
        <Menu ref="menus" id="overlay-menu" :model="getMenuItems(index)" :popup="true"></Menu>
      </template>
    </template>
    <div v-if="showEmpty && !texts.length" class="tw-text-slate-500">{{ t('empty.default') }}</div>
    <slot name="tail"></slot>
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed, ref } from 'vue'

import Menu from 'primevue/menu'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

interface IMenuConfig {
  label: string
  icon: string
  emitKey: string
  disabledIndexes?: number[]
}

const props = defineProps({
  texts: { type: Array as PropType<string[]>, required: true },
  interactable: { type: Boolean, default: false },
  overlayMenu: { type: Boolean, default: false },
  menus: { type: Array as PropType<IMenuConfig[]>, default: () => [] },
  showEmpty: { type: Boolean, default: false },
  maxWidth: { type: Number },
})
const emit = defineEmits(['interact', 'clickMenu'])

const tagMaxWidthStyle = computed(() => {
  return props.maxWidth ? { maxWidth: `${props.maxWidth}rem` } : {}
})

function handleInteract(event: Event, text: string, index: number) {
  if (!props.interactable) return
  if (props.overlayMenu) (menus.value[index] as Menu).toggle(event)
  emit('interact', text, index)
}

// Menu -------------------------------------------------

const menus = ref([])

function getMenuItems(index: number) {
  return props.menus
    .filter((menu) => !menu.disabledIndexes?.includes(index))
    .map((menu) => ({
      label: menu.label,
      icon: menu.icon,
      command: () => emit('clickMenu', menu.emitKey),
    }))
}

// ------------------------------------------------------
</script>
