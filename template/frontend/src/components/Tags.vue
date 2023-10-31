<template>
  <div class="tw-flex tw-flex-wrap tw-gap-1">
    <template v-if="texts.length">
      <button
        v-for="(text, index) in texts"
        @click="$emit('interact', text, index)"
        v-tooltip.bottom="{
          value: t('template', { th: 'คลิกเพื่อลบ', en: 'Click to remove' }),
          disabled: !interactable,
        }"
        :class="{
          'hover:tw-bg-slate-200 active:tw-scale-95': interactable,
          'tw-cursor-default': !interactable,
        }"
        class="tw-relative tw-px-4 tw-py-1 tw-rounded-full tw-duration-150 tw-bg-tri-100"
      >
        {{ text }}
        <span v-if="interactable" class="tw-ml-2">
          <i class="fa-solid fa-xmark fa-xs tw-text-slate-500"></i>
        </span>
        <span class="tw-ml-2" @click="alertFunc()">
          <i class="fa-solid fa-circle-chevron-down tw-text-slate-500"></i>
        </span>
      </button>
    </template>
    <div v-if="showEmpty" class="tw-text-slate-500">{{ t('empty.default') }}</div>
    <slot name="tail"></slot>
  </div>
</template>
<script lang="ts" setup>
import { PropType } from 'vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

defineProps({
  texts: { type: Array as PropType<string[]>, required: true },
  interactable: { type: Boolean, default: false },
  showEmpty: { type: Boolean, default: false },
})
defineEmits(['interact'])

function alertFunc(){
  alert("test index")
}
</script>
