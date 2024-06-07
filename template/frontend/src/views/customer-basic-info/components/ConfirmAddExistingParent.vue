<template>
  <Dialog v-model:visible="visible" type="warn">
    <div class="tw-text-center">
      <div class="tw-text-lg tw-font-medium">
        {{ t('instruction.confirmAddNewParent.title') }}
      </div>
      <div class="tw-flex tw-items-center">
        <label class="tw-mr-2 tw-mb-0 tw-mt-2 tw-w-44 tw-text-right">{{ t('title.parent') }}</label>
        <InputBox
          id="fullname"
          disabled
          readOnly
          :modelValue="props.parent ? getFullname(props.parent) : ''"
          type="text"
          class="tw-w-full tw-my-0"
        />
      </div>
      <div class="tw-flex tw-items-center">
        <label class="tw-mr-2 tw-mb-0 tw-mt-2 tw-w-44 tw-text-right">{{
          t('title.ofMinor')
        }}</label>
        <InputBox
          id="fullname"
          disabled
          readOnly
          :modelValue="props.customer ? getFullname(props.customer) : ''"
          type="text"
          class="tw-w-full tw-my-0"
        />
      </div>
      <div class="tw-flex tw-items-center tw-mt-2">
        <label class="tw-mr-2 tw-mb-0 tw-mt-2 tw-w-44 tw-text-right"
          >{{ t('title.relation') }}<span class="tw-text-red-500">*</span></label
        >
        <InputBox
          id="relation"
          v-model="relation"
          type="dropdown"
          :options="RELATION_CHOICES"
          :isI18n="true"
          class="tw-w-full tw-my-0 tw-text-left"
        />
      </div>
    </div>
    <template #action>
      <div class="tw-flex tw-items-center tw-justify-center tw-gap-2 tw-mt-6">
        <Button
          @click="visible = false"
          :label="t('common.cancel')"
          icon="fa-solid fa-caret-left"
          buttonType="leftSlash"
          rounded
          class="c-btn-slate"
        />
        <Button
          @click="handleAddExistingParent"
          :label="t('common.confirm')"
          icon="fa-solid fa-caret-right"
          :isLoading="isLoading"
          :disabled="isLoading || !relation"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </div>
    </template>
  </Dialog>
</template>

<script setup lang="ts">
import { ref, PropType, computed } from 'vue'
import axios, { AxiosError } from 'axios'

import InputBox from '@/components/InputBox.vue'
import Dialog from '@/components/Dialog.vue'
import Message from 'primevue/message'

import { getFullname } from '@/utils/profile'
import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

import { useRoute, useRouter } from 'vue-router'
const route = useRoute()
const router = useRouter()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { RELATION_CHOICES } from '@/defaults'
import { ICustomerProfile } from '@/types/data'
const relation = ref()

const visible = ref(false)
defineExpose({ visible })

const props = defineProps({
  customer: { type: Object as PropType<ICustomerProfile>, require: true },
  parent: { type: Object as PropType<ICustomerProfile>, require: true },
})

// get affiliate
import { accountAuthStore } from '@/stores/auth'
const affiliate = computed(() => accountAuthStore.affiliate)

// validate
import { ValidationError } from 'joi'
import { validateHN } from '@/views/customer-info/validators/customer'
import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()
const validationError = ref<ValidationError>()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

async function handleAddExistingParent() {
  try {
    validationError.value = undefined
    displayMessage.value.isShown = false

    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // Check customer permission
    const params = { cid: props.customer?.id, pid: route.query.pid, relation: relation.value }
    const result = await axios.put('/api/customer_account/parent', { params })

    console.log(result.data)

    // Emit event for existing customer handling
    // emit('toHandleLeaveForExistCustomer', {
    //   customer: customer,
    //   customer_permission: customerPermission,
    // })
  } catch (error) {
    displayMessage.value.severity = 'error'
    console.error(error)

    if (error instanceof ValidationError) {
      validationError.value = error
      displayMessage.value.message = t('error.invalidCustomerProfile')
    } else if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    } else {
      displayMessage.value.message = t('error.unknown')
    }

    displayMessage.value.isShown = true
  } finally {
    setLoading(false)
  }
}
</script>
