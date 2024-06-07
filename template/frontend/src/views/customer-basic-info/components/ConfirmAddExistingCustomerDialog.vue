<template>
  <Dialog v-model:visible="visible" type="warn">
    <div class="tw-text-center">
      <div class="tw-text-lg tw-font-medium">
        {{ t('instruction.confirmAddExistingCustomer.title') }}
      </div>
      <Message
        v-if="displayMessage.isShown"
        :severity="displayMessage.severity"
        :closable="false"
        class="tw-text-left"
      >
        {{ displayMessage.message }}
      </Message>
      <div class="tw-flex tw-items-center">
        <label class="tw-mr-2 tw-mb-0 tw-mt-2 tw-w-24">{{ t('title.customerName') }}</label>
        <InputBox
          id="fullname"
          disabled
          readOnly
          :modelValue="props.customer ? getFullname(props.customer) : ''"
          type="text"
          class="tw-w-full tw-my-0"
        />
      </div>
      <div class="tw-flex tw-items-center">
        <label class="tw-mr-2 tw-pr-2 tw-mb-0 tw-mt-2 tw-w-24 tw-justify-end tw-flex">
          <div>HN</div>
          <span class="tw-text-red-500">*</span>
        </label>
        <InputBox id="hn" type="text" class="tw-w-full tw-my-0" v-model="hn" />
      </div>
      <div class="tw-my-3">{{ t('instruction.confirmAddExistingCustomer.subtitle') }}</div>
      <div class="tw-bg-slate-100 tw-mx-auto tw-rounded-lg tw-py-3 tw-font-medium">
        {{ affiliate.name_en }}
        <span v-if="affiliate.name_th">({{ affiliate.name_th }})</span>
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
          @click="validation"
          :label="t('common.confirm')"
          icon="fa-solid fa-caret-right"
          :isLoading="isLoading"
          :disabled="isLoading || !hn"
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

import { ICustomerProfile } from '@/types/data'

const visible = ref(false)
defineExpose({ visible })

const props = defineProps({
  customer: { type: Object as PropType<ICustomerProfile> },
})

const hn = ref()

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

async function validation() {
  try {
    validationError.value = undefined
    displayMessage.value.isShown = false

    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // Validate schema
    const validation = validateHN(hn.value)
    if (validation.error) throw validation.error

    // Check HN availability
    await axios.get('/api/partner-customer/check_hn', { params: { hn: hn.value } })

    // Check customer permission
    const params = { customer_id: props.customer?.id, hn: hn.value }
    const customerPermission = await axios.get('/api/partner-customer/is_permitted', { params })

    // check consent and permission
    const isMinorCustomer = props.customer?.parent_id != undefined
    if (!isMinorCustomer) {
      if (!customerPermission.data.is_active || !customerPermission.data.is_permitted) {
        return router.push({
          name: 'consentTypes',
          query: {
            cid: props.customer?.id,
            hn: hn.value,
            isActive: customerPermission.data.is_active,
            isPermitted: customerPermission.data.is_permitted,
          },
        })
      }
    } else if (isMinorCustomer) {
      return router.push({
        name: 'parentTypes',
        query: {
          cid: props.customer?.id,
          hn: hn.value,
          isActive: customerPermission.data.is_active,
          isPermitted: customerPermission.data.is_permitted,
          isParentPermitted: customerPermission.data.is_parent_permitted
        },
      })
    }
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
