<template>
  <Dialog
    v-model:visible="visible"
    type="warning"
    noLabel="common.cancel"
    yesLabel="common.confirm"
    @confirm="emit('confirm')"
  >
    <div class="tw-text-center">
      <div>{{ t('instruction.confirmEditAffiliate[0]') }}</div>
      <div class="tw-my-6 tw-font-medium">
        {{ t('template', { th: affiliate?.name_th, en: affiliate?.name_en }) }}
      </div>
      <div class="tw-text-sm tw-text-slate-500">
        {{ t('instruction.confirmEditAffiliate[1]') }}
      </div>
    </div>
  </Dialog>
</template>
<script lang="ts" setup>
import { PropType, ref } from 'vue'

import Dialog from '@/components/Dialog.vue'

import { IAffiliate } from '@/types/data'

defineProps({
  affiliate: { type: Object as PropType<IAffiliate> },
})

const emit = defineEmits(['confirm'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const visible = ref(false)

defineExpose({ visible })
</script>
