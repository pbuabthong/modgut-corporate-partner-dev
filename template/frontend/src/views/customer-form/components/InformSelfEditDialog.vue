<template>
  <Dialog :visible="visible" type="warn" noLabel="common.previous" @close="emit('close')" onlyClose>
    <div class="tw-text-center">
      <div class="tw-text-xl tw-font-medium tw-mb-3">
        {{ t('instruction.informSelfEditCustomerProfile[0]') }}
      </div>
      <div>{{ t('instruction.informSelfEditCustomerProfile[1]') }}</div>
    </div>
  </Dialog>
</template>
<script lang="ts" setup>
import Dialog from '@/components/Dialog.vue'

defineProps({
  visible: { type: Boolean },
})
const emit = defineEmits(['close'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()
</script>
