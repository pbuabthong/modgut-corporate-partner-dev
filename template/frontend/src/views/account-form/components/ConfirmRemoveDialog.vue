<template>
    <Dialog
      v-model:visible="visible"
      type="warn"
      noLabel="common.cancel"
      yesLabel="common.confirm"
      @confirm="emit('confirm')"
    >
      <div class="tw-text-center">
        <div>{{ t('instruction.confirmRemoveAccount') }}</div>
        <div class="tw-mt-3 tw-mb-6 tw-font-medium">
          {{ account?.fullname }}<br />
          ({{ account?.email }})
        </div>
      </div>
    </Dialog>
  </template>
  <script lang="ts" setup>
  import { PropType, ref } from 'vue'
  
  import Dialog from '@/components/Dialog.vue'
  
  import { IAccountDT } from '@/types/data'
  
  defineProps({
    account: { type: Object as PropType<IAccountDT> },
  })
  
  const emit = defineEmits(['confirm'])
  
  import { useI18n } from 'vue-i18n'
  const { t } = useI18n()
  
  const visible = ref(false)
  
  defineExpose({ visible })
  </script>
  