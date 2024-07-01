<template>
  <div>
    <div class="tw-mb-10 tw-flex sm:tw-flex-row tw-flex-col tw-justify-between tw-gap-2">
      <Header :title="t('title.kitRegister')" icon="fa-solid fa-vial" class="tw-mr-5"></Header>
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
          <div
            class="tw-relative sm:tw-m-0 tw-m-2"
            v-if="showKitInfo && kit.package_name && kit.package_id"
          >
            <i class="fa-solid fa-caret-left tw-absolute -tw-left-1 tw-text-pri-800"></i>
            <span class="tw-bg-pri-800 tw-text-white tw-rounded-md tw-p-3 tw">
              {{ kit.package_id }} - {{ kit.package_name }}</span
            >
          </div>
        </div>
      </div>
      <InputBox
        id="doctor_partner_id"
        v-model="formData.doctor_partner_id"
        :label="t('title.kitDoctorPartner')"
        type="multiSelect"
        :options="doctors"
        optionGroupChildren="label"
        option-group-label=""
        v-model:invalid="validationState.doctor_partner_id.state"
        v-model:errorMessage="validationState.doctor_partner_id.message"
        showFilter
        :selection-limit="1"
        :help-text="t('instruction.pleaseSpecifyDoctor')"
        class="sm:tw-col-span-6 tw-col-span-12 sm:tw-order-4 tw-order-7"
      />
      <div
        class="sm:tw-col-span-5 tw-col-span-12 tw-flex tw-flex-col tw-justify-center sm:tw-order-5 tw-order-3"
      >
        <div class="tw-text-slate-500 tw-mb-1">{{ t('title.kitRegisterableAccountType') }}</div>
        <div>
          <template v-if="kit.package_account_type === 'my'">
            {{ t('title.adult') }}
          </template>
          <template v-else-if="kit.package_account_type === 'family'">
            {{ t('title.minor') }}
          </template>
          <template v-else>—</template>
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
        {{ getFullname(storedCustomer) }}
      </div>
    </div>
    <div class="tw-flex tw-justify-between tw-items-center tw-mt-6">
      <Button
        @click="handleGoBack()"
        buttonType="leftSlash"
        :label="t('common.previous')"
        icon="fa-solid fa-caret-left"
        rounded
        class="c-btn-slate"
      />
      <Button
        @click="checkRegisterAllowance"
        buttonType="rightSlash"
        :label="t('common.next')"
        icon="fa-solid fa-caret-right"
        rounded
        :disabled="!formData.hash_code || !allowPackage"
        class="c-btn-pri"
      />
    </div>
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
  </div>
</template>
<script lang="ts" setup>
import { reactive, ref, watch, onMounted, onBeforeMount } from 'vue'
import axios, { AxiosError } from 'axios'

import { IChoice } from '@/types'
import { IAccount, ITestKitPackage } from '@/types/data'

import Message from 'primevue/message'
import Header from '@/components/Header.vue'
import InputBox from '@/components/InputBox.vue'
import ConsentWarningDialog from './components/ConsentWarningDialog.vue'
import UndergoingKitWarningDialog from './components/UndergoingKitWarningDialog.vue'
import ExistingLabNumberConfirmDialog from './components/ExistingLabNumberConfirmDialog.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useDirty } from '@/composables/dirty'
const { setDirty, clearDirty } = useDirty()
setDirty()

import { TEST_KIT_REGISTRATION_INIT_STATE, TEST_KIT_PACKAGE_INIT_STATE } from '@/defaults'
const formData = reactive({ ...TEST_KIT_REGISTRATION_INIT_STATE })
const dataKeys = Object.keys(TEST_KIT_REGISTRATION_INIT_STATE)

// To toggle kit info
const showKitInfo = ref(false)

// Doctors ------------------------------------------------------

import { ROLE_IDS } from '@/modules/role'

import { useName } from '@/composables/name'
const { getFullname } = useName()

const doctors = ref<IChoice[]>([])

// Get list of doctors
async function getDoctors() {
  const params = { role_id: ROLE_IDS['Doctor'], affiliate_id: accountAuthStore.affiliate?.id }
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

// Check kit and show info --------------------------------------

import { formatHashCode } from '@/utils/kit'
import { validateHashCode, validateKitRegistration } from './validators/kit'

const kit = reactive<ITestKitPackage>({ ...TEST_KIT_PACKAGE_INIT_STATE })
const isChecking = ref(false)
const havePackageName = ref(false)

const allowPackage = ref(false)

async function getKitPackage(hash_code: string) {
  isChecking.value = true
  try {
    displayMessage.value.isShown = false
    const params = { hash_code, user_id: route.query.cid }
    const result = await axios.get('/api/kit/package', { params })
    havePackageName.value = result.data.package_name ? true : false
    kit.package_name = result.data.package_name
    kit.package_account_type = result.data.package_account_type
    kit.package_id = result.data.package_id
    if (
      (kit.package_id == 'P4' && !storedCustomer.value.parent_id) ||
      (kit.package_id != 'P4' && storedCustomer.value.parent_id)
    )
      throw new TypeError()
    allowPackage.value = true
  } catch (error) {
    console.error(error)
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      if (e.key === '') displayMessage.value.message = e.message
      displayMessage.value.isShown = true
    } else if (error instanceof TypeError) {
      displayMessage.value.message = t('error.typeOfRegistrableAccountNotMatch')
      displayMessage.value.isShown = true
    }
    // Disable submit button
    allowPackage.value = false
  } finally {
    isChecking.value = false
  }
}

watch(
  () => formData.hash_code,
  async (codeOrURL) => {
    // Reset old kit info
    Object.assign(kit, { ...TEST_KIT_PACKAGE_INIT_STATE })

    // Get hash code and check if it's a valid one
    const code = formatHashCode(codeOrURL)
    const validation = validateHashCode(code)
    if (validation.error) return
    formData.hash_code = code

    // Get kit package
    await getKitPackage(code)
  }
)

// –-------------------------------------------------------------

// Stored kit and customer --------------------------------------

import {
  storedRegistration,
  storedKitPackage,
  storedCustomer,
  initCustomerStore,
} from '@/stores/kitRegistration'

onBeforeMount(async () => {
  try {
    // Init customer information
    const cid = parseInt(route.query.cid as string)
    if (!storedCustomer.value.id) await initCustomerStore(cid)

    // Assign registration form with stored data
    Object.assign(formData, JSON.parse(JSON.stringify(storedRegistration.value)))
  } catch (error) {
    // TODO: Handle error on getting customer info
  }
})

// --------------------------------------------------------------

// Test kit registration ----------------------------------------

import { ValidationError } from 'joi'
import { scrollToTop } from '@/utils/screen'
import { IFormValidationState } from '@/types/form'
import { getInvalidKeys, setFormValidationStates } from '@/utils/form'
import { accountAuthStore } from '@/stores/auth'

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
    submit()
  } catch (error) {
    if (error instanceof ValidationError) {
      validationError.value = error
      scrollToTop()
    }
  }
}

function handleGoBack() {
  router.push({ name: 'registerExisting', query: { htid: route.query.htid } })
}

async function submit() {
  // Store registration data
  storedRegistration.value = JSON.parse(JSON.stringify(formData))
  storedKitPackage.value = JSON.parse(JSON.stringify(kit))

  // Check if `hash_code` is available to register
  try {
    const params = { params: { hash_code: formData.hash_code } }
    await axios.get('/api/kit/registered', params)
    clearDirty()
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

// --------------------------------------------------------------

// Consent Warning ----------------------------------------------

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

onMounted(() => {
  if (!route.query.cid) router.push({ name: 'registerExisting' })
  else getActiveConsent()
})

// –-------------------------------------------------------------

// Check exist lab test -----------------------------------------

const undergoingKitWarningDialog = ref()
const existingLabNumberConfirmDialog = ref()

async function checkRegisterAllowance() {
  try {
    const params = { user_id: route.query.cid, lab_number: formData.lab_number }
    const result = await axios.get('/api/kit/register', { params })
    
    // On not active customer
    if (!result.data.is_active_clientship) throw Error(t('error.clientshipStatusIsInactive'))

    // On under going test kit found
    else if (result.data.has_undergoing) undergoingKitWarningDialog.value.visible = true

    // On existing lab number found
    else if (formData.lab_number.length > 0 && result.data.existing_lab_number)
      existingLabNumberConfirmDialog.value.visible = true

    // Otherwise
    else confirm()
  } catch (error) {
    console.error(`Error getting allowance of register new test kit: ${error}`)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    } else if (error instanceof Error) {
      displayMessage.value.message = error.message
    } else {
      displayMessage.value.message = t('error.unknown')
    }
    displayMessage.value.isShown = true
  }
}

// –-------------------------------------------------------------

// Auto fill hash code from URL ---------------------------------

onMounted(() => {
  const hashCode = route.query.htid as string
  // If there's a hash code in kitRegistration store and it's not the same as the one in URL
  // then assign the hash code from the store and set the URL hash code as a stored value
  // Otherwise, assign the hash code from the URL
  if (storedRegistration.value.hash_code && storedRegistration.value.hash_code !== hashCode) {
    formData.hash_code = storedRegistration.value.hash_code
    clearDirty()
    router.replace({ query: { ...route.query, htid: storedRegistration.value.hash_code } })
  } else if (hashCode) formData.hash_code = hashCode
})

// --------------------------------------------------------------
</script>
