<template>
  <Dialog
    v-model:visible="visible"
    type="warn"
    noLabel="common.cancel"
    yesLabel="common.confirm"
    @confirm="emit('confirm')"
  >
    <div class="tw-text-center">
      <div class="tw-text-lg tw-font-medium">
        {{
          t(
            parent && !route.query.isExistingCustomer && !route.query.cid
              ? 'instruction.confirmNewMinor'
              : parent && (route.query.isExistingCustomer || route.query.cid)
              ? 'instruction.confirmNewParent'
              : 'instruction.confirmNewCustomer[0]'
          )
        }}
      </div>
      <div class="tw-my-3">
        <div class="tw-text-lg tw-font-bold tw-pb-1">
          {{
            storedCustomerIdentifier.fullname
              ? storedCustomerIdentifier.fullname
              : getFullname(customer)
          }}
        </div>
        <div class="tw-text-sm tw-font-semibold">
          (HN: {{ storedCustomerIdentifier.hn ? storedCustomerIdentifier.hn : customer.hn }})
        </div>
      </div>
      <div v-if="parent" class="tw-my-3 tw-flex tw-gap-1 tw-justify-center tw-items-center">
        <div class="tw-text-md">{{ t('title.parent') }}:</div>
        <div class="tw-text-lg tw-font-medium">{{ getFullname(parent) }}</div>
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

import { IAffiliate, ICustomerProfile, IParentProfile } from '@/types/data'

import { useRoute } from 'vue-router'
const route = useRoute()

defineProps({
  customer: { type: Object as PropType<ICustomerProfile | IParentProfile>, required: true },
  parent: { type: Object as PropType<IParentProfile> },
  affiliate: { type: Object as PropType<IAffiliate>, required: true },
})
const emit = defineEmits(['confirm'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useName } from '@/composables/name'
const { getFullname } = useName()

const visible = ref(false)

defineExpose({ visible })

// Customer ------------------------------------------------------

import { storedCustomerIdentifier } from '@/stores/kitRegistration'

// ---------------------------------------------------------------
</script>
