<template>
  <Dialog
    v-model:visible="visible"
    type="warn"
    noLabel="common.cancel"
    yesLabel="common.confirm"
    @confirm="emit('confirm')"
  >
    <div class="tw-text-center">
      <div>{{ t('instruction.confirmRemoveAffiliate') }}</div>
      <div class="tw-mt-3 tw-mb-6 tw-font-medium">
        {{ t('template', { th: affiliate?.name_th, en: affiliate?.name_en }) }}<br />
        ({{ affiliate?.primary_email }})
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
