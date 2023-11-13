<template>
  <Dialog v-model:visible="visible" type="success">
    <div class="tw-text-center">
      <div>{{ message }}</div>
    </div>
    <template #action>
      <div class="tw-flex tw-items-center tw-justify-center tw-gap-2 tw-mt-6">
        <Button
          @click="emit('close')"
          :label="closeLabel"
          icon="fa-solid fa-xmark"
          rounded
          buttonType="rightSlash"
          class="c-btn-slate"
        />
      </div>
    </template>
  </Dialog>
</template>
<script lang="ts" setup>
import Dialog from '../Dialog.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

defineProps({
  visible: { type: Boolean, default: false },
  message: { type: String, default: t('common.success') },
  closeLabel: { type: String, default: t('common.close') },
})
const emit = defineEmits(['close'])
</script>
