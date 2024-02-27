<template>
  <div class="tw-flex tw-gap-6 tw-items-center">
    <div :style="{ width: width }" class="tw-text-slate-500 sm:tw-min-w-[6rem] tw-text-left">
      {{ title }}
    </div>
    <div>
      <slot></slot>
      <div v-if="emptyMessage" class="tw-text-slate-500">
        {{ displayingEmptyMessage }}
      </div>
    </div>
  </div>
</template>
<script lang="ts" setup>
import { computed } from 'vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const props = defineProps({
  title: { type: String },
  emptyMessage: { type: [Boolean, String], default: false },
  width: { type: String },
})

const displayingEmptyMessage = computed(() => {
  if (props.emptyMessage === true) return t('empty.default')
  else if (props.emptyMessage) return props.emptyMessage
  else return ''
})
</script>
