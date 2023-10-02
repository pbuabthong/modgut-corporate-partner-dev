<template>
  <Dialog
    v-model:visible="visible"
    noLabel="common.cancel"
    yesLabel="common.submit"
    type="warning"
    @confirm="emit('confirm')"
  >
    <div class="tw-text-center">
      <div class="tw-font-medium tw-mb-6">
        {{ t('instruction.confirmCustomerProfileOnKitRegister[0]') }}
      </div>
      <div class="tw-text-slate-500">
        {{ t('common.ps') }}: {{ t('instruction.confirmCustomerProfileOnKitRegister[1]') }}
      </div>
    </div>
  </Dialog>
</template>
<script lang="ts" setup>
import { ref } from 'vue'
import Dialog from '@/components/Dialog.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const emit = defineEmits(['confirm'])

const visible = ref(false)

defineExpose({ visible })
</script>
