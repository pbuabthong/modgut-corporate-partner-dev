<template>
  <div class="tw-flex tw-flex-wrap tw-gap-1">
    <button
      v-for="(text, index) in texts"
      @click="$emit('interact', text, index)"
      v-tooltip.bottom="{ value: t('template', { th: 'คลิกเพื่อลบ', en: 'Click to remove' }), disabled: !interactable }"
      :class="{
        'hover:tw-bg-slate-200 active:tw-scale-95': interactable,
        'tw-cursor-default': !interactable,
      }"
      class="tw-relative tw-px-4 tw-py-1 tw-rounded-full tw-duration-150 tw-bg-pri-100"
    >
      {{ text }}
    </button>
  </div>
</template>
<script lang="ts" setup>
import { PropType } from 'vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

defineProps({
  texts: { type: Array as PropType<string[]>, required: true },
  interactable: { type: Boolean, default: false },
})
defineEmits(['interact'])
</script>
