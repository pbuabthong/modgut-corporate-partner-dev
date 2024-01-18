<template>
  <Dialog
    v-model:visible="visible"
    @confirm="emit('confirm')"
    type="warning"
    :yesLabel="t('common.submit')"
    :noLabel="t('common.cancel')"
  >
    <div class="tw-text-center">
      <div class="tw-text-lg tw-font-medium tw-mb-3">
        {{ t('instruction.confirmSubmitQuestionnaire[0]') }}
      </div>
      <div>{{ t('instruction.confirmSubmitQuestionnaire[1]') }}</div>
    </div>
  </Dialog>
</template>
<script lang="ts" setup>
import { computed } from 'vue'

import Dialog from '@/components/Dialog.vue'

const props = defineProps({
  confirming: {
    type: Boolean,
    default: false,
  },
})
const emit = defineEmits(['confirm', 'update:confirming'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const visible = computed({
  get() {
    return props.confirming
  },
  set(val) {
    emit('update:confirming', val)
  },
})
</script>
