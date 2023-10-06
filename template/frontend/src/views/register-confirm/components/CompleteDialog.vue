<template>
  <Dialog v-model:visible="visible" type="success">
    <div class="tw-text-center">
      {{ t('instruction.successfulKitRegistration') }}
    </div>
    <template #action>
      <div class="tw-text-center">
        <Button
          @click="emit('next')"
          buttonType="rightSlash"
          :label="t('common.next')"
          icon="fa-solid fa-caret-right"
          rounded
          class="c-btn-pri"
        />
      </div>
    </template>
  </Dialog>
</template>
<script lang="ts" setup>
import { ref } from 'vue'

import Dialog from '@/components/Dialog.vue'
import Button from '@/components/Button.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const emit = defineEmits(['next'])

const visible = ref(false)

defineExpose({ visible })
</script>
