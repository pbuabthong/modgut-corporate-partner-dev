<template>
    <Dialog
      v-model:visible="visible"
      type="warn"
      noLabel="common.cancel"
      yesLabel="common.confirm"
      @confirm="emit('confirm')"
    >
      <p class="tw-text-center tw-text-lg tw-font-bold">
        {{ t('instruction.confirmSendConsentRequest.confirm') }}
      </p>
      <div v-if="route.query.isWithdraw">
        <p class="tw-text-center my-2">
          {{
            route.query.channel == 'mobile'
              ? t('instruction.confirmSendConsentRequest.withdraw.mobile')
              : t('instruction.confirmSendConsentRequest.withdraw.email')
          }}
        </p>
      </div>
      <div v-else>
        <p class="tw-text-center my-2">
          {{
            route.query.channel == 'mobile'
              ? t('instruction.confirmSendConsentRequest.give.mobile')
              : t('instruction.confirmSendConsentRequest.give.email')
          }}
        </p>
      </div>
      <div class="tw-text-center tw-text-pri-800 tw-bg-slate-100 tw-text-lg tw-font-bold py-2 my-3">
        {{ props.destination }}
      </div>
      <p class="tw-text-center tw-font-medium">
        {{ t('title.customerName') }}: <span class="tw-font-bold">{{ props.fullname }}</span>
      </p>
      <p class="tw-text-center tw-font-medium">{{ t('title.hn') }}: {{ props.hn }}</p>
    </Dialog>
  </template>
  <script lang="ts" setup>
  import { useRoute } from 'vue-router'
  const route = useRoute()
  import { ref } from 'vue'
  import Dialog from '@/components/Dialog.vue'
  const emit = defineEmits(['confirm'])
  import { useI18n } from 'vue-i18n'
  const { t } = useI18n()
  const visible = ref(false)
  const props = defineProps({
    destination: { type: String, required: true },
    hn: { type: String, required: true },
    fullname: { type: String, required: true },
  })
  defineExpose({ visible })
  </script>