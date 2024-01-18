<template>
  <Dialog
    v-model:visible="visible"
    @confirm="emit('confirm')"
    type="warning"
    :yesLabel="t('common.confirm')"
    :noLabel="t('common.cancel')"
  >
    <div class="tw-text-center">
      <div class="tw-mb-3">{{ t('instruction.printQuestionnaire[0]') }}</div>
      <div class="tw-font-medium tw-text-tet-500">
        {{ t('instruction.printQuestionnaire[1]') }}<br />
        {{ t('instruction.printQuestionnaire[2]') }}
      </div>
    </div>
  </Dialog>
</template>
<script lang="ts" setup>
import { ref } from 'vue'

import Dialog from '@/components/Dialog.vue'

const emit = defineEmits(['confirm'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const visible = ref(false)

defineExpose({ visible })
</script>
