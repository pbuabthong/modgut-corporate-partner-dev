<template>
  <Dialog
    v-model:visible="visible"
    noLabel="common.cancel"
    yesLabel="common.submit"
    type="warning"
    @confirm="emit('confirm')"
  >
    <div class="tw-text-center">
      <div class="tw-border-b tw-pb-6 tw-mb-6">
        <div>{{ t('instruction.confirmKitRegistration[0]') }}</div>
        <div class="tw-font-medium tw-my-3">
          <div class="tw-mb-1">{{ registration.hash_code }}</div>
          <div class="tw-text-sm">({{ t('title.labNumber') }}: {{ registration.lab_number }})</div>
        </div>
        <div>{{ t('instruction.confirmKitRegistration[1]') }}</div>
        <div
          class="tw-font-medium tw-text-xl tw-my-3 tw-bg-slate-200 tw-text-pri-900 tw-rounded-lg tw-p-3"
        >
          {{ kit.package_name }}
        </div>
        <div>
          {{ t('instruction.confirmKitRegistration[2]') }}
          {{ t('title.hn') }}: {{ customer.hn }}
        </div>
        <div>{{ t('title.fullname') }}: {{ getFullname(customer) }}</div>
      </div>
      <div class="tw-font-medium tw-my-3">{{ t('instruction.confirmKitRegistration[3]') }}</div>
      <div class="tw-text-slate-500">{{ t('instruction.confirmKitRegistration[4]') }}</div>
    </div>
  </Dialog>
</template>
<script lang="ts" setup>
import { PropType, ref } from 'vue'

import Dialog from '@/components/Dialog.vue'

import { getFullname } from '@/utils/profile'
import { ICustomerProfile, ITestKitPackage, ITestKitRegistration } from '@/types/data'

defineProps({
  registration: { type: Object as PropType<ITestKitRegistration>, required: true },
  kit: { type: Object as PropType<ITestKitPackage>, required: true },
  customer: { type: Object as PropType<ICustomerProfile>, required: true },
})
const emit = defineEmits(['confirm'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const visible = ref(false)

defineExpose({ visible })
</script>
