<template>
  <Dialog
    v-model:visible="visible"
    type="warning"
    noLabel="common.cancel"
    yesLabel="common.confirm"
    @confirm="emit('confirm')"
  >
    <div class="tw-text-center">
      <div class="tw-text-lg tw-font-medium">{{ t('instruction.confirmNewCustomer[0]') }}</div>
      <div class="tw-my-3">
        <div class="tw-text-lg">{{ getFullname(customer) }}</div>
        <div class="tw-text-sm">(HN: {{ customer.hn }})</div>
      </div>
      <div>{{ t('instruction.confirmNewCustomer[1]') }}</div>
      <div class="tw-my-3 tw-p-3 tw-rounded-lg tw-bg-slate-100 tw-text-lg">
        <div>{{ t('template', { th: affiliate.name_th, en: affiliate.name_en }) }}</div>
        <div v-if="affiliate.location" class="tw-text-sm">({{ affiliate.location }})</div>
      </div>
    </div>
  </Dialog>
</template>
<script lang="ts" setup>
import { PropType, ref } from 'vue'

import Dialog from '@/components/Dialog.vue'

import { IAffiliate, ICustomerProfile } from '@/types/data'

defineProps({
  customer: { type: Object as PropType<ICustomerProfile>, required: true },
  affiliate: { type: Object as PropType<IAffiliate>, required: true },
})
const emit = defineEmits(['confirm'])

import { useI18n } from 'vue-i18n'
import { getFullname } from '@/utils/profile'
const { t } = useI18n()

const visible = ref(false)

defineExpose({ visible })
</script>
