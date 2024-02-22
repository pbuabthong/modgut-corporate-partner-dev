<template>
  <Dialog v-model:visible="visible" type="success">
    <div class="tw-text-center">
      {{ t('success.customerProfileEditing') }}
    </div>
    <template #action>
      <div class="tw-text-center">
        <Button
          @click="emit('next')"
          buttonType="rightSlash"
          :label="requiredConsent ? t('action.consentRe-request') : t('common.done')"
          :icon="requiredConsent ? 'fa-solid fa-arrow-rotate-left' : 'fa-solid fa-check'"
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

defineProps({
  requiredConsent: { type: Boolean },
})

const emit = defineEmits(['next'])

const visible = ref(false)

defineExpose({ visible })
</script>
