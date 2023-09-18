<template>
  <div>
    <div
      v-show="requireChecking"
      :class="{ '-tw-translate-y-32': !requireChecking }"
      class="tw-fixed tw-top-6 tw-inset-x-0 tw-w-full tw-flex tw-justify-center tw-duration-150"
    >
      <button
        @click="checkExistingCustomer"
        :class="{
          'c-btn-amber-light': !isChecked,
          'c-btn-emerald-light tw-cursor-default': isChecked,
        }"
        class="tw-px-6 tw-py-3 tw-rounded-full"
      >
        <span v-if="isChecked">
          <i class="fa-solid fa-circle-check tw-mr-1"></i>
        </span>
        <span v-else>
          <i class="fa-solid fa-user-check tw-mr-1"></i>
        </span>
        {{ isChecked ? t('title.checkedExistingCustomer') : t('title.checkExistingCustomer') }}
      </button>
    </div>
    <template v-if="isExisting"></template>
  </div>
</template>
<script lang="ts" setup>
import { PropType, ref, watch } from 'vue'
import axios from 'axios'

import { ICustomerProfile } from '@/types/data'
import { getCSRFConfig } from '@/utils/auth'

interface IExistingCustomer {
  id: number
  identification_card_number: string
  first_name: string
  last_name: string
}

const props = defineProps({
  formData: {
    type: Object as PropType<ICustomerProfile>,
    required: true,
  },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const existings = ref<IExistingCustomer[]>([])
const isExisting = ref(false)
const requireChecking = ref(false)
const isChecked = ref(false)

watch(
  () => [
    props.formData.identification_card_number,
    props.formData.first_name,
    props.formData.last_name,
  ],
  () => {
    requireChecking.value = true
    isChecked.value = false
  }
)

async function checkExistingCustomer() {
  if (isChecked.value) return
  const body = {
    identification_card_number: props.formData.identification_card_number,
    first_name: props.formData.first_name,
    last_name: props.formData.last_name,
  }
  try {
    const result = await axios.post('/api/customer/check', body, getCSRFConfig())
    existings.value = result.data
    if (!existings.value.length) return
    isExisting.value = true
  } catch (error) {
    console.error(error)
  } finally {
    isChecked.value = true
    setTimeout(() => (requireChecking.value = false), 3000)
  }
}
</script>
