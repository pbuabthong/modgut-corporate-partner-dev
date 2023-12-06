<template>
  <Dialog v-model:visible="visible" type="warning" noLabel="common.cancel" yesLabel="common.save">
    <div class="tw-text-center">
      <div class="tw-mb-6">
        {{ t('instruction.undergoingTestKit.title') }}
      </div>
      <hr />
      <div class="tw-mt-6 tw-text-sm">
        {{ t('instruction.undergoingTestKit.subtitle') }}
      </div>
      <div class="tw-text-sm tw-text-blue-500">customerservice@modgut.com</div>
    </div>
    <template #action>
      <div class="tw-flex tw-items-center tw-justify-center tw-gap-2 tw-mt-6">
        <Button
          @click="visible = false"
          :label="t('common.close')"
          icon="fa-solid fa-xmark"
          rounded
          buttonType="leftSlash"
          class="c-btn-slate"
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

const visible = ref(false)

defineExpose({ visible })
</script>
