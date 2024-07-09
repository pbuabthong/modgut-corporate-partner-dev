<template>
  <Container :title="t('title.changePassword')" icon="fa-solid fa-key" type="2Columns">
    <template #top>
      <Message
        v-if="displayMessage.isShown"
        :severity="displayMessage.severity"
        :closable="false"
        class="tw-mb-6"
      >
        {{ displayMessage.message }}
      </Message>
    </template>
    <template #left>
      <div class="tw-flex tw-flex-col tw-gap-6">
        <span class="tw-flex tw-flex-col tw-gap-2">
          <InlineDisplay :title="t('title.fullname')">
            <span class="tw-text-lg tw-font-semibold"> {{ getFullname(accountAuthStore) }}</span>
          </InlineDisplay>
          <InlineDisplay :title="t('title.email')">
            <span class="tw-font-semibold tw-text-teal-800">{{ accountAuthStore.email }}</span>
          </InlineDisplay>
        </span>
        <span>{{ t('instruction.changePassword') }}</span>
        <span>
          <div class="tw-font-semibold tw-mb-3">
            {{ t('instruction.passwordPolicy.passwordPolicy') }}
          </div>
          <ul class="tw-list-disc tw-flex tw-flex-col tw-gap-2 tw-pl-5">
            <li v-for="(_, i) in 5">{{ t(`instruction.passwordPolicy.list[${i}]`) }}</li>
          </ul>
        </span>
      </div>
    </template>
    <template #right>
      <div class="tw-grid tw-grid-cols tw-gap-6">
        <template v-for="(field, key) in fields">
          <InputBox
            v-if="checkNewAccountHiddenField(key)"
            :id="(key as string)"
            v-model="(data[field.dataKey as keyof IPassword])"
            :label="t(field.label)"
            :type="(field.type as InputBoxType)"
            v-model:invalid="validationState[field.dataKey].state"
            v-model:errorMessage="validationState[field.dataKey].message"
            class="tw-w-full lg:tw-col-span-2 sm:tw-col-span-6 tw-col-span-12"
          />
        </template>
      </div>
      <div class="tw-flex tw-items-center tw-justify-end tw-gap-3 tw-mt-16">
        <Button
          @click="handleGoingBack"
          :label="t('common.cancel')"
          icon="fa-solid fa-xmark"
          buttonType="rightSlash"
          rounded
          class="c-btn-slate"
        ></Button>
        <Button
          @click="submit"
          :label="t('common.save')"
          icon="fa-solid fa-floppy-disk"
          buttonType="rightSlash"
          rounded
          :isLoading="isLoading"
          :disabled="isLoading"
          class="c-btn-pri"
        ></Button>
      </div>
      <Dialog
        type="success"
        v-model:visible="successful"
        :message="t('success.changePassword')"
        noLabel="common.close"
        centered
        onlyClose
        @close="refreshPage"
      />
    </template>
  </Container>
</template>
<script lang="ts" setup>
import { reactive, ref } from 'vue'

import Message from 'primevue/message'
import Dialog from '@/components/Dialog.vue'
import Container from '@/components/Container.vue'
import InlineDisplay from '@/components/InlineDisplay.vue'
import InputBox from '@/components/InputBox.vue'
import Button from '@/components/Button.vue'

import { refreshPage } from '@/utils/screen'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

import { useToast } from '@/composables/toast'
const { showToast } = useToast()

// Routing ------------------------------------------------------

function handleGoingBack() {
  return router.go(-1)
}

// --------------------------------------------------------------

// Form Data ----------------------------------------------------

import { fields } from './configs/passwordConfig'

import { accountAuthStore } from '@/stores/auth'

import { CHANGE_PASSWORD_INIT_STATE } from '@/defaults'
import { InputBoxType } from '@/types'
import { IPassword } from '@/types/data'

import { useName } from '@/composables/name'
const { getFullname } = useName()

const data = ref<IPassword>({ ...CHANGE_PASSWORD_INIT_STATE })

// --------------------------------------------------------------

// Check Passwordless -------------------------------------------

function checkNewAccountHiddenField(key: string) {
  // Ignore if field is not `currentPassword`
  if (key !== 'currentPassword') return true

  // Check if current user is passwordless, then hide `currentPassword` field
  return accountAuthStore.has_password
}

// --------------------------------------------------------------

// Validation and Submission ------------------------------------

import axios, { AxiosError } from 'axios'
import { getCSRFConfig } from '@/utils/auth'

import { ValidationError } from 'joi'
import { validateChangePassword } from './validators/changePassword'
import { getInvalidKeys, setFormValidationStates } from '@/utils/form'
import { IFormValidationState } from '@/types/form'

const dataKeys = Object.keys(CHANGE_PASSWORD_INIT_STATE)
const validationState = reactive<IFormValidationState>(setFormValidationStates(dataKeys))

const successful = ref(false)

async function submit() {
  try {
    // Reset display message
    displayMessage.value.isShown = false

    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // Get data
    const body = data.value

    // Validate
    const validate = validateChangePassword(body, !accountAuthStore.has_password)
    if (validate.error) throw validate.error

    // Submit changing password
    const result = await axios.put('/api/auth/password', body, getCSRFConfig())

    // Reset form
    data.value = { ...CHANGE_PASSWORD_INIT_STATE }

    // Display success message modal
    successful.value = true

    // Show toast message
    if (!result.data.notified) return
    showToast('success', t('success.notifiedStaff'), t('instruction.notifyChangedPassword'))
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof ValidationError) {
      const ve = error as ValidationError
      const invalidKeys = getInvalidKeys(ve)
      invalidKeys.forEach((k) => {
        validationState[k as string].state = true
        const message = ve.details.find((d) => d.context?.label === k)?.message
        validationState[k as string].message = message as string
      })
      displayMessage.value.message = t('error.invalidChangingPassword')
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
