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
          <InlineDisplay :title="t('title.fullname')"
            ><span class="tw-text-lg tw-font-semibold">{{
              getFullname(accountAuthStore)
            }}</span></InlineDisplay
          >
          <InlineDisplay :title="t('title.email')"
            ><span class="tw-font-semibold tw-text-teal-800">afbc@mail.com</span></InlineDisplay
          >
        </span>
        <span>{{ t('instruction.changePassword') }}</span>
        <span>
          <div class="tw-font-semibold tw-mb-3">
            {{ t('instruction.passwordPolicy.passwordPolicy') }}
          </div>
          <ul class="tw-list-disc tw-flex tw-flex-col tw-gap-2 tw-pl-5">
            <li>{{ t('instruction.passwordPolicy.list[0]') }}</li>
            <li>{{ t('instruction.passwordPolicy.list[1]') }}</li>
            <li>{{ t('instruction.passwordPolicy.list[2]') }}</li>
            <li>{{ t('instruction.passwordPolicy.list[3]') }}</li>
            <li>{{ t('instruction.passwordPolicy.list[4]') }}</li>
          </ul>
        </span>
      </div>
    </template>
    <template #right>
      <div class="tw-grid tw-grid-cols tw-gap-6">
        <InputBox
          v-for="(field, key) in fields"
          :id="(key as string)"
          v-model="(data[field.dataKey as keyof IPassword])"
          :label="t(field.label)"
          :type="(field.type as InputBoxType)"
          v-model:invalid="validationState[field.dataKey].state"
          v-model:errorMessage="validationState[field.dataKey].message"
          class="tw-w-full lg:tw-col-span-2 sm:tw-col-span-6 tw-col-span-12"
        ></InputBox>
      </div>
      <div class="tw-flex tw-items-center tw-justify-end tw-gap-3 tw-mt-16">
        <Button
          @click="handleGoingBack"
          :label="t('common.cancel')"
          icon="fa-solid fa-xmark"
          buttonType="rightSlash"
          rounded
          class="c-btn-slate"
        />
        <Button
          @click="submit"
          :label="t('common.save')"
          icon="fa-solid fa-floppy-disk"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </div>
    </template>
  </Container>
</template>

<script lang="ts" setup>
import Container from '@/components/Container.vue'
import InlineDisplay from '@/components/InlineDisplay.vue'
import InputBox from '@/components/InputBox.vue'
import Button from '@/components/Button.vue'
import Message from 'primevue/message'
import { reactive, ref } from 'vue'

import { fields } from './configs/passwordConfig'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { accountAuthStore } from '@/stores/auth'
import { getFullname } from '@/utils/profile'

import { useRouter } from 'vue-router'
const router = useRouter()
function handleGoingBack() {
  return router.push({ name: 'dashboard' })
}

// Data of the form
import { CHANGE_PASSWORD_INIT_STATE, INITIAL_DISPLAY_STATE } from '@/assets/default'
import { InputBoxType } from '@/types'
import { IPassword } from '@/types/data'
const data = ref<IPassword>({ ...CHANGE_PASSWORD_INIT_STATE })

import { validateChangePassword } from './validators/changePassword'
import { ValidationError } from 'joi'
import { getInvalidKeys, setFormValidationStates } from '@/utils/form'
import { IFormValidationState } from '@/types/form'

const dataKeys = Object.keys(CHANGE_PASSWORD_INIT_STATE)
const validationState = reactive<IFormValidationState>(setFormValidationStates(dataKeys))
const displayMessage = reactive({ ...INITIAL_DISPLAY_STATE })

const submit = async () => {
  displayMessage.isShown = false
  try {
    const body = data.value
    const validate = validateChangePassword(body)
    if (validate.error) throw validate.error
  } catch (error) {
    displayMessage.severity = 'error'
    if (error instanceof ValidationError) {
      const ve = error as ValidationError
      const invalidKeys = getInvalidKeys(ve)
      invalidKeys.forEach((k) => {
        validationState[k as string].state = true
        const message = ve.details.find((d) => d.context?.label === k)?.message
        validationState[k as string].message = message as string
      })
    }else{
      console.error(error)
    }
  }
}
</script>
