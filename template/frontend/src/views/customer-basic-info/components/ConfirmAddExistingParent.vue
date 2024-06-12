<template>
  <Dialog v-model:visible="visible" type="warn">
    <div class="tw-text-center">
      <div class="tw-text-lg tw-font-medium">
        {{ t('instruction.confirmAddNewParent.title') }}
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
import { ref, PropType } from 'vue'
import axios, { AxiosError } from 'axios'
import { getCSRFConfig } from '@/utils/auth'

import InputBox from '@/components/InputBox.vue'
import Dialog from '@/components/Dialog.vue'
import Message from 'primevue/message'

import { getFullname } from '@/utils/profile'
import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

import { useRoute } from 'vue-router'
const route = useRoute()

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

// validate
import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

const emit = defineEmits(['success'])

async function handleAddExistingParent() {
  try {
    displayMessage.value.isShown = false

    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // New Minor: Existing Adult
    if (route.name == 'registerNewMinorBasicInfo') {
      const customer = props.customer
      if (customer) {
        customer.parent_id = props.parent?.id
        customer.relation = relation.value

        // Create New Minor with Existing Parent
        const result = await axios.post(
          '/api/customer_account/info',
          props.customer,
          getCSRFConfig()
        )

        emit('success', {
          success: true,
          cid: result.data.id,
          hn: result.data.hn,
          from: 'registerNewMinorBasicInfo',
        })
      }
    } else {
      // update new parent
      const body = {
        cid: props.customer?.id,
        pid: route.query.pid,
        relation: relation.value,
      }
      await axios.put('/api/customer_account/parent', body, getCSRFConfig())

      // Emit event for success
      emit('success', { success: true })
    }
  } catch (error) {
    displayMessage.value.severity = 'error'
    console.error(error)

    if (error instanceof AxiosError) {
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
