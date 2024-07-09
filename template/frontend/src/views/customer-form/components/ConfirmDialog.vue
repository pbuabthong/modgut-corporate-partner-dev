<template>
  <Dialog
    v-model:visible="visible"
    type="warn"
    noLabel="common.cancel"
    yesLabel="common.confirm"
    @confirm="emit('confirm')"
  >
    <div class="tw-text-center">
      <div class="tw-text-lg tw-font-medium">{{ t('instruction.confirmEditCustomer[0]') }}</div>
      <div class="tw-my-3">
        <div class="tw-text-lg">{{ getFullname(customer) }}</div>
        <div class="tw-text-sm">(HN: {{ customer.hn }})</div>
      </div>
      <div>{{ t('instruction.confirmEditCustomer[1]') }}</div>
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
const { t } = useI18n()

import { useName } from '@/composables/name'
const { getFullname } = useName()

const visible = ref(false)

defineExpose({ visible })
</script>
