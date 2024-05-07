<template>
  <Dialog v-model:visible="visible" type="warn" noLabel="common.cancel" yesLabel="common.confirm" @confirm="emit('confirm')">
    <div class="tw-text-center">
      <div class="tw-text-lg tw-font-medium tw-mb-3">{{ t('instruction.undergoingTestKit.title') }}</div>
      <div>{{ t('instruction.undergoingTestKit.subtitle') }}</div>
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
