<template>
  <Dialog
    v-model:visible="visible"
    noLabel="common.cancel"
    yesLabel="common.submit"
    type="warn"
    @confirm="emit('confirm')"
  >
    <div class="tw-text-center">
      <div class="tw-border-b tw-pb-6 tw-mb-6">
        <div>{{ t('instruction.confirmKitRegistration[0]') }}</div>
        <div class="tw-font-medium tw-my-3">
          <div class="tw-mb-1">{{ registration.hash_code }}</div>
          <div v-if="registration.lab_number.length > 0" class="tw-text-sm">
            ({{ t('title.labNumber') }}: {{ registration.lab_number }})
          </div>
        </div>
        <div>{{ t('instruction.confirmKitRegistration[1]') }}</div>

        <div
          class="tw-font-medium tw-text-xl tw-my-3 tw-bg-slate-200 tw-text-pri-900 tw-rounded-lg tw-p-3 tw-cursor-pointer tw-flex"
          :class="{ 'hover:tw-underline hover:tw-text-pri-800': kit.package_name }"
          @click="showKitInfo = !showKitInfo"
        >
          <span class="tw-flex tw-items-center tw-justify-center tw-gap-3 tw-w-full">
            <div>{{ kit.package_name || kit.package_id || '—' }}</div>

            <span>
              <i v-if="kit.package_name" class="fa-solid fa-circle-info tw-text-pri-900"></i>
              <span
                class="tw-absolute tw-ml-3"
                v-if="showKitInfo && kit.package_name && kit.package_id"
              >
                <i class="fa-solid fa-caret-left tw-absolute -tw-left-1 tw-text-pri-800"></i>
                <span
                  class="tw-bg-pri-800 tw-text-white tw-rounded-md tw-p-3 tw-text-sm tw-truncate"
                  >{{ kit.package_id }} - {{ kit.package_name }}
                </span>
              </span>
            </span>
          </span>
        </div>
        <div>
          {{
            t('instruction.confirmKitRegistration[2]', {
              typeOfCustomer: (customer.parent_id
                ? t('title.minor')
                : t('title.customer')
              ).toLowerCase(),
            })
          }}
          {{ t('title.hn') }}: {{ customer.hn }}
        </div>
        <div>{{ t('title.fullname') }}: {{ getFullname(customer) }}</div>
      </div>
      <div class="tw-font-bold tw-my-3">
        {{ t('instruction.confirmKitAndProfileOnKitRegister[0]') }}
      </div>
      <div class="tw-text-rose-500 tw-mb-5">
        {{ t('instruction.confirmKitAndProfileOnKitRegister[1]') }}
      </div>
      <div class="tw-font-semibold tw-text-slate-600">
        {{ t('instruction.confirmKitAndProfileOnKitRegister[2]') }}
      </div>
    </div>
  </Dialog>
</template>
<script lang="ts" setup>
import { PropType, ref } from 'vue'

import Dialog from '@/components/Dialog.vue'

import { ICustomerProfile, ITestKitPackage, ITestKitRegistration } from '@/types/data'

defineProps({
  registration: { type: Object as PropType<ITestKitRegistration>, required: true },
  kit: { type: Object as PropType<ITestKitPackage>, required: true },
  customer: { type: Object as PropType<ICustomerProfile>, required: true },
})
const emit = defineEmits(['confirm'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useName } from '@/composables/name'
const { getFullname } = useName()

const visible = ref(false)

// To toggle kit info
const showKitInfo = ref(false)

defineExpose({ visible })
</script>
