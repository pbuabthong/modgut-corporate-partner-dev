<template>
  <div>
    <Header :title="t('title.kitRegister')" icon="fa-solid fa-vial" class="tw-mb-6" />
    <div class="tw-grid tw-grid-cols-12 tw-gap-3">
      <InputBox
        id="hash_code"
        v-model="formData.hash_code"
        :label="t('id.kit')"
        v-model:invalid="validationState.hash_code.state"
        v-model:errorMessage="validationState.hash_code.message"
        required
        :disabled="isChecking"
        class="tw-col-span-6"
      />
      <InputBox
        id="lab_number"
        v-model="formData.lab_number"
        :label="t('title.labNumber')"
        type="mask"
        mask="999-999-9999"
        v-model:invalid="validationState.lab_number.state"
        v-model:errorMessage="validationState.lab_number.message"
        required
        class="tw-col-span-6"
      />
      <div class="tw-col-span-6 tw-flex tw-flex-col tw-justify-center">
        <div class="tw-text-slate-500 tw-mb-1">{{ t('title.kitPackage') }}</div>
        <div>{{ kit.package_name || '—' }}</div>
      </div>
      <InputBox
        id="doctor_partner_id"
        v-model="formData.doctor_partner_id"
        :label="t('title.kitDoctorPartner')"
        type="dropdown"
        :options="doctors"
        v-model:invalid="validationState.doctor_partner_id.state"
        v-model:errorMessage="validationState.doctor_partner_id.message"
        showFilter
        required
        class="tw-col-span-6"
      />
      <div class="tw-col-span-5 tw-flex tw-flex-col tw-justify-center">
        <div class="tw-text-slate-500 tw-mb-1">{{ t('title.kitRegisterableAccountType') }}</div>
        <div>
          {{
            kit.package_account_type ? t(`title.kitAccountType.${kit.package_account_type}`) : '—'
          }}
        </div>
      </div>
      <div class="tw-text-right tw-text-slate-500 tw-flex tw-flex-col tw-justify-center">
        {{ t('title.kitCustomer') }}:
      </div>
      <div class="tw-col-span-6 tw-flex tw-flex-col tw-justify-center">
        {{ getFullname(customer) }}
      </div>
    </div>
    <div class="tw-flex tw-justify-between tw-items-center tw-mt-6">
      <Button
        @click="router.go(-1)"
        buttonType="leftSlash"
        :label="t('common.previous')"
        icon="fa-solid fa-caret-left"
        rounded
        class="c-btn-slate"
      />
      <Button
        @click="confirm"
        buttonType="rightSlash"
        :label="t('common.submit')"
        icon="fa-solid fa-caret-right"
        rounded
        class="c-btn-pri"
      />
    </div>
    <Dialog
      v-model:visible="confirming"
      noLabel="common.cancel"
      yesLabel="common.submit"
      type="warning"
      @confirm="submit"
    >
      <div class="tw-text-center">
        <div class="tw-border-b tw-pb-6 tw-mb-6">
          <div>{{ t('instruction.confirmKitRegistration[0]') }}</div>
          <div class="tw-font-medium tw-my-3">
            <div class="tw-mb-1">{{ formData.hash_code }}</div>
            <div class="tw-text-sm">({{ t('title.labNumber') }}: {{ formData.lab_number }})</div>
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
  </div>
</template>
<script lang="ts" setup>
import { reactive, ref, watch } from 'vue'
import { IDropdownOption } from '@/types'

import { IAccount } from '@/types/data'

import Header from '@/components/Header.vue'
import InputBox from '@/components/InputBox.vue'
import Dialog from '@/components/Dialog.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { TEST_KIT_REGISTRATION_INITIATE_STATE } from '@/assets/default'
const formData = reactive({ ...TEST_KIT_REGISTRATION_INITIATE_STATE })
const dataKeys = Object.keys(TEST_KIT_REGISTRATION_INITIATE_STATE)

import axios from 'axios'

// Doctors ------------------------------------------------------

import { getFullname } from '@/utils/profile'

const doctors = ref<IDropdownOption[]>([])

// Get list of doctors
async function getDoctors() {
  const params = { role_id: 4 }
  try {
    const result = await axios.get('/api/staff_account/staff_list', { params })
    doctors.value = result.data.map((doctor: IAccount) => ({
      label: getFullname(doctor),
      value: doctor.id,
    }))
  } catch (error) {}
}
getDoctors()

// --------------------------------------------------------------

// Customer -----------------------------------------------------

import { testKitRegistrationStore } from '@/stores/kit'
const customer = ref(testKitRegistrationStore.customer)

// Get customer info and set to store
async function getCustomerInfo() {
  const params = { id: route.query.cid }
  try {
    const result = await axios.get('/api/customer_account/info', { params })
    Object.assign(testKitRegistrationStore.customer, {
      id: result.data.id,
      hn: result.data.hn,
      ...result.data.custom_user,
    })
  } catch (error) {
    // TODO: Handle error on getting customer info
  }
}
getCustomerInfo()

// --------------------------------------------------------------

// Check kit and show info -----------------------------------

import { validateTestKitCode, validateKitRegistration } from './validators/kit'

const KIT_INITIATE_STATE = { package_name: '', package_account_type: '' }
const kit = reactive({ ...KIT_INITIATE_STATE })
const isChecking = ref(false)

watch(
  () => formData.hash_code,
  async (val) => {
    // Reset old kit info
    Object.assign(kit, { ...KIT_INITIATE_STATE })
    // Validate test kit code pattern, on valid, get kit package
    const validation = validateTestKitCode(val)
    if (validation.error) return
    await getKitPackage(val)
  }
)

async function getKitPackage(hash_code: string) {
  isChecking.value = true
  try {
    const params = { hash_code }
    const result = await axios.get('/api/kit/package', { params })
    kit.package_name = result.data.package_name
    kit.package_account_type = result.data.package_account_type
  } catch (error) {
  } finally {
    isChecking.value = false
  }
}

// –-------------------------------------------------------------

// Test kit registration ----------------------------------------

import { ValidationError } from 'joi'
import { scrollToTop } from '@/utils/screen'
import { IFormValidationState } from '@/types/form'
import { getInvalidKeys, setFormValidationStates } from '@/utils/form'

const confirming = ref(false)

const validationError = ref() // TODO: Assign type 'ValidationError' and fix type error on watching
const validationState = reactive<IFormValidationState>(setFormValidationStates(dataKeys))

watch(validationError, (ve: ValidationError) => {
  if (!ve) return
  const invalidKeys = getInvalidKeys(ve)
  invalidKeys.forEach((k) => {
    validationState[k as string].state = true
    const message = ve.details.find((d) => d.context?.label === k)?.message
    validationState[k as string].message = message as string
  })
})

function confirm() {
  validationError.value = undefined
  try {
    const validation = validateKitRegistration(formData)
    if (validation.error) throw validation.error
    confirming.value = true
  } catch (error) {
    if (error instanceof ValidationError) {
      validationError.value = error
      scrollToTop()
    }
  }
}

function submit() {
  // Set test kit registration into a store
  Object.assign(testKitRegistrationStore.registration, formData)
  router.push({ name: 'registerKitConfirmProfile' })
}

// –-------------------------------------------------------------
</script>
