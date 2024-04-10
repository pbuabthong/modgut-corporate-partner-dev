<template>
    <Dialog
      v-model:visible="visible"
      type="warn"
      noLabel="common.cancel"
      yesLabel="common.confirm"
      @confirm="emit('confirm')"
    >
      <div class="tw-text-center">
        <div>{{ t('instruction.confirmEditAccount[0]') }}</div>
        <div class="tw-my-6 tw-font-medium">
          {{ account?.fullname }}<br />
          ({{ account?.email }})
        </div>
        <div class="tw-text-sm tw-text-slate-500">
          {{ t('instruction.confirmEditAccount[1]') }}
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
  