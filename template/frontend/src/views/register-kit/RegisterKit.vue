<template>
  <div>
    <div class="tw-mb-10 tw-flex sm:tw-flex-row tw-flex-col tw-gap-2">
      <Header :title="t('title.kitRegister')" icon="fa-solid fa-vial" class="tw-mr-5"></Header>
      <div class="tw-ml-auto"><CustomerInfoWithHN linebreak /></div>
    </div>
    <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
      {{ displayMessage.message }}
    </Message>
    <div class="tw-grid tw-grid-cols-12 tw-gap-3">
      <InputBox
        id="hash_code"
        v-model="formData.hash_code"
        :label="t('id.kit')"
        v-model:invalid="validationState.hash_code.state"
        v-model:errorMessage="validationState.hash_code.message"
        required
        :disabled="isChecking"
        class="sm:tw-col-span-6 tw-col-span-12 tw-order-1"
      />
      <InputBox
        id="lab_number"
        v-model="formData.lab_number"
        :label="t('title.labNumber')"
        type="text"
        v-model:invalid="validationState.lab_number.state"
        v-model:errorMessage="validationState.lab_number.message"
        required
        class="sm:tw-col-span-6 tw-col-span-12 sm:tw-order-2 tw-order-6"
      />
      <div class="tw-col-span-6 tw-flex tw-flex-col tw-justify-center sm:tw-order-3 tw-order-2">
        <div class="tw-text-slate-500 tw-mb-1">{{ t('title.kitPackage') }}</div>
        <div class="tw-flex tw-gap-3 sm:tw-flex-row tw-flex-col">
          <div
            class="tw-cursor-pointer tw-flex tw-gap-3 tw-items-center"
            :class="{ 'hover:tw-underline hover:tw-text-pri-800': kit.package_name }"
            @click="showKitInfo = !showKitInfo"
          >
            <div>{{ kit.package_name || kit.package_id || '—' }}</div>
            <i v-if="havePackageName" class="fa-solid fa-circle-info tw-text-pri-900"></i>
          </div>
          <div class="tw-relative sm:tw-m-0 tw-m-2" v-if="showKitInfo && kit.package_name">
            <i class="fa-solid fa-caret-left tw-absolute -tw-left-1 tw-text-pri-800"></i>
            <span class="tw-bg-pri-800 tw-text-white tw-rounded-md tw-p-3 tw">{{
              kit.package_fullname
            }}</span>
          </div>
        </div>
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
        class="sm:tw-col-span-6 tw-col-span-12 sm:tw-order-4 tw-order-7"
      />
      <div
        class="sm:tw-col-span-5 tw-col-span-12 tw-flex tw-flex-col tw-justify-center sm:tw-order-5 tw-order-3"
      >
        <div class="tw-text-slate-500 tw-mb-1">{{ t('title.kitRegisterableAccountType') }}</div>
        <div>
          {{
            kit.package_account_type ? t(`title.kitAccountType.${kit.package_account_type}`) : '—'
          }}
        </div>
      </div>
      <div
        class="tw-text-right tw-text-slate-500 tw-flex tw-flex-col tw-justify-center sm:tw-order-6 tw-order-4"
      >
        {{ t('title.kitCustomer') }}:
      </div>
      <div
        class="sm:tw-col-span-6 tw-col-span-12 tw-flex tw-flex-col tw-justify-center sm:tw-order-7 tw-order-5 sm:tw-ml-5 tw-ml-0 lg:tw-ml-0"
      >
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
        @click="checkRegisterAllowance"
        buttonType="rightSlash"
        :label="t('common.submit')"
        icon="fa-solid fa-caret-right"
        rounded
        :disabled="!kit.package_name"
        class="c-btn-pri"
      />
    </div>
    <ConfirmDialog
      ref="confirmDialog"
      :registration="formData"
      :kit="kit"
      :customer="customer"
      @confirm="submit"
    />
    <!-- No Active Consent Warning Modal -->
    <ConsentWarningDialog
      ref="consentWarningDialog"
      :isLoading="isLoadingConsentStatus"
      @recheckConsent="getActiveConsent"
      @giveConsent="router.push({ name: 'consentTypes', query: { ...route.query } })"
    />
    <!-- Undergoing Test Kit Warning Modal -->
    <UndergoingKitWarningDialog ref="undergoingKitWarningDialog" />
    <!-- Confirm register with existing lab number -->
    <ExistingLabNumberConfirmDialog ref="existingLabNumberConfirmDialog" @confirm="confirm" />
    <!-- Warning if customer already have test kit progress in system -->
    <AlreadyHavePendingKitDialog />
  </div>
</template>
<script lang="ts" setup>
import { reactive, ref, watch, onMounted } from 'vue'
import axios, { AxiosError } from 'axios'

import { IChoice } from '@/types'
import { IAccount, ITestKitPackage } from '@/types/data'

import Message from 'primevue/message'
import Header from '@/components/Header.vue'
import InputBox from '@/components/InputBox.vue'
import ConfirmDialog from './components/ConfirmDialog.vue'
import ConsentWarningDialog from './components/ConsentWarningDialog.vue'
import UndergoingKitWarningDialog from './components/UndergoingKitWarningDialog.vue'
import ExistingLabNumberConfirmDialog from './components/ExistingLabNumberConfirmDialog.vue'
import AlreadyHavePendingKitDialog from './components/AlreadyHavePendingKitDialog.vue'
import CustomerInfoWithHN from '@/views/customer-info/components/CustomerInfoWithHN.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { TEST_KIT_REGISTRATION_INIT_STATE } from '@/assets/default'
const formData = reactive({ ...TEST_KIT_REGISTRATION_INIT_STATE })
const dataKeys = Object.keys(TEST_KIT_REGISTRATION_INIT_STATE)

// To toggle kit info
const showKitInfo = ref(false)

// Doctors ------------------------------------------------------

import { getFullname } from '@/utils/profile'

const doctors = ref<IChoice[]>([])

// Get list of doctors
async function getDoctors() {
  const params = { role_id: 5, affiliate_id: accountAuthStore.affiliate?.id }
  try {
    const result = await axios.get('/api/staff_account/list', { params })
    doctors.value = result.data.map((doctor: IAccount) => ({
      label: getFullname(doctor),
      value: doctor.id,
    }))
  } catch (error) {}
}
getDoctors()

// --------------------------------------------------------------

// Customer -----------------------------------------------------

import { testKitRegistrationStore, storePersist, restore, getPersist } from '@/stores/kit'

import { useCustomer } from '@/composables/customer'
const { getCustomerInfo } = useCustomer()

const customer = ref(testKitRegistrationStore.customer)

// Get customer info and set to store
async function storeCustomerInfo() {
  try {
    const result = await getCustomerInfo(parseInt(route.query.cid as string))
    Object.assign(testKitRegistrationStore.customer, result)
  } catch (error) {
    // TODO: Handle error on getting customer info
  }
}
storeCustomerInfo()

// --------------------------------------------------------------

// Check kit and show info -----------------------------------

import { formatHashCode } from '@/utils/kit'
import { validateHashCode, validateKitRegistration } from './validators/kit'

const KIT_INIT_STATE = {
  package_name: '',
  package_account_type: '',
  package_id: '',
  package_fullname: '',
}

const kit = reactive<ITestKitPackage>({ ...KIT_INIT_STATE })
const isChecking = ref(false)
const havePackageName = ref(false)

watch(
  () => formData.hash_code,
  async (codeOrURL) => {
    // Reset old kit info
    Object.assign(kit, { ...KIT_INIT_STATE })

    // Get hash code and check if it's a valid one
    const code = formatHashCode(codeOrURL)
    const validation = validateHashCode(code)
    if (validation.error) return
    formData.hash_code = code

    // Get kit package
    await getKitPackage(code)
  }
)

async function getKitPackage(hash_code: string) {
  isChecking.value = true
  try {
    displayMessage.value.isShown = false
    const params = { hash_code }
    const result = await axios.get('/api/kit/package', { params })
    havePackageName.value = result.data.only_package_name ? true : false
    kit.package_name = result.data.only_package_name
    kit.package_account_type = result.data.package_account_type
    kit.package_id = result.data.package_id
    kit.package_fullname = result.data.package_name
  } catch (error) {
    console.error(error)
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      if (e.key === '') displayMessage.value.message = e.message
      displayMessage.value.isShown = true
    }
    // Disable submit button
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
import { accountAuthStore } from '@/stores/auth'

const confirmDialog = ref()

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
    confirmDialog.value.visible = true
  } catch (error) {
    if (error instanceof ValidationError) {
      validationError.value = error
      scrollToTop()
    }
  }
}

async function submit() {
  // Set test kit registration into a store
  Object.assign(testKitRegistrationStore.registration, formData)
  storePersist()
  // Check if `hash_code` is available to register
  try {
    const params = { params: { hash_code: formData.hash_code } }
    await axios.get('/api/kit/registered', params)
    router.push({ name: 'registerKitConfirmProfile' })
  } catch (error) {
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    }
    displayMessage.value.isShown = true
  }
}

// Initialize form data from persisted data on same customer id
if (parseInt(route.query.cid as string) === getPersist()) {
  restore()
  Object.assign(formData, { ...testKitRegistrationStore.registration })
  customer.value = testKitRegistrationStore.customer
}

// --------------------------------------------------------------

// Consent Warning ---------------------------------------------

import { useLoading } from '@/composables/loading'
const { isLoading: isLoadingConsentStatus, setLoading: setConsentStatusLoading } = useLoading()

const consentWarningDialog = ref()

async function getActiveConsent() {
  try {
    setConsentStatusLoading(true)
    const params = { user_id: route.query.cid }
    const result = await axios.get('/api/consent/is_active', { params })
    consentWarningDialog.value.visible = !result.data.is_active
  } catch (error) {
    console.error(`Error getting active consent: ${error}`)
  } finally {
    setConsentStatusLoading(false)
  }
}

onMounted(() => getActiveConsent())

// –-------------------------------------------------------------

// Check exist lab test ----------------------------------------

const undergoingKitWarningDialog = ref()
const existingLabNumberConfirmDialog = ref()
const alreadyHavePendingKitDialog = ref()

async function checkRegisterAllowance() {
  try {
    const params = { user_id: route.query.cid, lab_number: formData.lab_number }
    const result = await axios.get('/api/kit/register', { params })
    if (result.data.has_undergoing) undergoingKitWarningDialog.value.visible = true
    else if (result.data.existing_lab_number) existingLabNumberConfirmDialog.value.visible = true
    else if (result.data.already_have_pending_kit) alreadyHavePendingKitDialog.value.visible = true
    else confirm()
  } catch (error) {
    console.error(`Error getting allowance of register new test kit: ${error}`)
  }
}

// –-------------------------------------------------------------

// Auto fill hash code from URL ---------------------------------

onMounted(() => {
  const hashCode = route.query.htid as string
  if (hashCode) formData.hash_code = hashCode
})

// --------------------------------------------------------------
</script>
