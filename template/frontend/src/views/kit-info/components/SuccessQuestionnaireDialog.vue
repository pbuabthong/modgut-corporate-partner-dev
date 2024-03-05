<template>
  <Dialog
    v-model:visible="visible"
    type="success"
    @close="emit('close')"
    :noLabel="t('common.leavePage')"
    onlyClose
  >
    <div class="tw-text-center">
      <div class="tw-text-lg tw-font-medium tw-mb-3">
        {{ t('success.successSubmitQuestionnaire') }}
      </div>
    </div>
  </Dialog>
</template>
<script lang="ts" setup>
import { computed } from 'vue'

import Dialog from '@/components/Dialog.vue'

const props = defineProps({
  success: { type: Boolean, default: false },
})
const emit = defineEmits(['close', 'update:success'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const visible = computed({
  get() {
    return props.success
  },
  set(val) {
    emit('update:success', val)
  },
})
</script>
