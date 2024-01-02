<template>
  <div class="tw-flex tw-font-medium tw-items-center tw-justify-center">
    <div class="tw-bg-red-100 tw-px-4 tw-py-3 tw-rounded-lg">
      {{ t('title.customerName') }}: {{ identifier.fullname }}
      <span class="tw-mx-5"><br v-if="isBreakLine" /></span> {{ t('title.hn') }}:
      {{ mask(identifier.hn, MASK_HN) }}
    </div>
  </div>
</template>

<script lang="ts" setup>
import { ref } from 'vue'
import { useI18n } from 'vue-i18n'
import { useRoute } from 'vue-router'
import { mask } from '@/utils/mask'
import {
  MASK_HN,
  CUSTOMER_IDENTIFIER_INIT_STATE,
  CUSTOMER_PROFILE_FORM_INIT_STATE,
} from '@/assets/default'
const route = useRoute()

const { t } = useI18n()

// Customer Info --------------------------------------------------
import { ICustomerIdentifier, ICustomerProfile } from '@/types/data'
const customer = ref<ICustomerProfile>({ ...CUSTOMER_PROFILE_FORM_INIT_STATE })
const identifier = ref<ICustomerIdentifier>({ ...CUSTOMER_IDENTIFIER_INIT_STATE })

import { getCustomerInfo } from '@/modules/customer'
import { getFullname } from '@/utils/profile'
async function initCustomerInfo() {
  const result = await getCustomerInfo(parseInt(route.query.cid as string))
  customer.value = result
  identifier.value = { hn: result.hn, fullname: getFullname(result) }
}
initCustomerInfo()

defineProps({
  isBreakLine: { type: Boolean, default: false },
})
</script>
