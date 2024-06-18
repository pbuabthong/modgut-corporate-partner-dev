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
      {{ t('title.customerName') }}:
      <span class="tw-font-bold">{{ customerRegistrationIdentifier.fullname }}</span>
    </p>
    <p class="tw-text-center tw-font-medium">
      {{ t('title.hn') }}:
      {{ customerRegistrationIdentifier.hn }}
    </p>
  </Dialog>
</template>
<script lang="ts" setup>
import { ref } from 'vue'
import Dialog from '@/components/Dialog.vue'

import { useRoute } from 'vue-router'
const route = useRoute()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const props = defineProps({
  destination: { type: String, required: true },
})
const emit = defineEmits(['confirm'])

const visible = ref(false)

defineExpose({ visible })

// Customer Info --------------------------------------------------

import { customerRegistrationIdentifier } from '@/stores/customer'

// ----------------------------------------------------------------
</script>
