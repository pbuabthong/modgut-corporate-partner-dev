<template>
  <div>
    <div class="tw-flex tw-justify-end tw-mb-6">
      <CurrentRegistrationInfo linebreak />
    </div>
    <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
      {{ displayMessage.message }}
    </Message>
    <div class="tw-flex tw-justify-between tw-items-center tw-mb-6">
      <Button
        @click="handleBack"
        buttonType="leftSlash"
        :label="t('common.previous')"
        icon="fa-solid fa-caret-left"
        rounded
        class="c-btn-slate"
      />
      <Button
        @click="print()"
        :label="t('common.print')"
        size="large"
        icon="fa-solid fa-print"
        :disabled="getFoundActiveConsentStatus(false)"
        class="c-btn-pri"
      />
      <Button
        @click="handleNext"
        buttonType="rightSlash"
        :label="t('common.next')"
        icon="fa-solid fa-caret-right"
        rounded
        :isLoading="isLoading"
        :disabled="isLoading || getFoundActiveConsentStatus(false) || enableGoingNext"
        class="c-btn-pri"
      />
    </div>
    <iframe
      v-if="getFoundActiveConsentStatus(true)"
      id="consent"
      :src="consentFile"
      class="tw-w-full tw-aspect-video"
    ></iframe>
    <div v-if="route.name === 'consentPreview'" class="tw-mt-6">
      <Message v-if="success" severity="success" :closable="false">
        {{ t('success.givenConsent') }}
      </Message>
      <div class="tw-grid sm:tw-grid-cols-2 tw-grid-cols-1 tw-gap-6">
        <InputBox
          id="consent-number-given"
          :modelValue="consentInfo.amount"
          :label="t('title.consentNumberGiven')"
          :disabled="true"
        />
        <InputBox
          id="consent-method"
          :modelValue="consentInfo.consent_type"
          :label="t('title.consentType')"
          :disabled="true"
        />
        <InputBox
          id="consent-date"
          :modelValue="consentInfo.consent_date"
          :label="t('date.consent')"
          :disabled="true"
        />
        <InputBox
          id="consent-advisor"
          :modelValue="consentInfo.consent_requester"
          :label="t('title.consentRequester')"
          :disabled="true"
        />
      </div>
      <div class="tw-text-right tw-mt-6">
        <Button
          v-if="getFoundActiveConsentStatus(false)"
          @click=""
          :label="t('action.consentWithdraw')"
          icon="fa-solid fa-times"
          size="large"
          class="c-btn-tri-light"
        />
      </div>
    </div>
    <Dialog
      v-model:visible="confirming"
      type="warn"
      noLabel="common.cancel"
      yesLabel="common.save"
      :disabled="isLoading || !confirmSent"
      @confirm="createConsent"
    >
      <div class="tw-text-center">
        <div class="tw-mb-6">
          {{ t('instruction.confirmConsent[0]') }}
          <span class="tw-font-medium">{{ getFullname(accountAuthStore) }}</span
          ><br />
          {{ t('instruction.confirmConsent[1]') }}<br />
          <div class="tw-font-medium tw-text-lg tw-my-3">{{ getFullname(customer) }}</div>
          {{ t('instruction.confirmConsent[2]') }}
        </div>
        <div class="tw-text-slate-500">{{ t('instruction.confirmConsent[3]') }}</div>
        <div class="tw-mt-6">
          <Checkbox inputId="confirm-sent" v-model="confirmSent" :binary="true" class="tw-mr-2" />
          <label for="confirm-sent" class="tw-mb-0">{{ t('common.confirm') }}</label>
        </div>
      </div>
    </Dialog>
  </div>
</template>
<script lang="ts" setup>
import { computed, ref, watch } from 'vue'

import Message from 'primevue/message'
import Checkbox from 'primevue/checkbox'
import Dialog from '@/components/Dialog.vue'
import Button from '@/components/Button.vue'
import InputBox from '@/components/InputBox.vue'
import CurrentRegistrationInfo from '@/views/register/components/CurrentRegistrationInfo.vue'

import { accountAuthStore } from '@/stores/auth'
import { scrollToBottom } from '@/utils/screen'
import { IConsentInfo, ICustomerProfile } from '@/types/data'
import { getFullname } from '@/utils/profile'
import { getCSRFConfig } from '@/utils/auth'
import { getPartnerHostname } from '@/utils/partner'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

// Customer -----------------------------------------

import { useCustomer } from '@/composables/customer'
const { getCustomerInfo } = useCustomer()

const customer = ref<ICustomerProfile>({ ...CUSTOMER_PROFILE_FORM_INIT_STATE })

async function initCustomer() {
  const cid = parseInt(route.query.cid as string)
  customer.value = await getCustomerInfo(cid)
}
initCustomer()

// --------------------------------------------------

// Partner Config Data -----------------------------------

import { usePartner } from '@/composables/partner'
const { partnerInfo } = usePartner()

// Consent ------------------------------------------

import axios, { AxiosError } from 'axios'
import dayjs from 'dayjs'

const consentInfo = ref<IConsentInfo>({ ...CONSENT_INFO_INIT_STATE })

const successConsentFile = ref()
const successFilePath = ref('')

async function getActiveConsent() {
  try {
    const params = { params: { user_id: route.query.cid } }
    const result = await axios.get('/api/consent/info', params)
    consentInfo.value = result.data as IConsentInfo
    consentInfo.value.consent_date = dayjs(consentInfo.value.consent_date).format('DD/MM/YYYY')
    successFilePath.value = result.data.file_path
  } catch (error) {
    console.error(error)
  }
}

watch(
  () => successFilePath.value,
  (newVal) => {
    const hostname = getPartnerHostname(partnerInfo.value)
    successConsentFile.value = `${hostname}/api/consent/files/${newVal}`
  }
)

getActiveConsent()

// --------------------------------------------------

// Print consent ------------------------------------

import { CONSENT_INFO_INIT_STATE, CUSTOMER_PROFILE_FORM_INIT_STATE } from '@/assets/default'

const confirming = ref(false)
const printed = ref(false)
const confirmSent = ref(false)
const enableGoingNext = computed(() => route.name === 'consentPrint' && !printed.value)

const consentFile = ref()
const filePath = ref('')

const foundActiveConsent = ref(false)

function getFoundActiveConsentStatus(defaultStatus: boolean) {
  // If the route is consentPreview, return the value of foundActiveConsent
  if (route.name === 'consentPreview') return !foundActiveConsent.value
  return defaultStatus
}

async function getActiveConsentPreview() {
  try {
    const params = { params: { user_id: route.query.cid } }
    const result = await axios.get('/api/consent/info', params)
    consentInfo.value = result.data as IConsentInfo
    consentInfo.value.consent_date = dayjs(consentInfo.value.consent_date).format('DD/MM/YYYY')
    filePath.value = result.data.file_path
    foundActiveConsent.value = true
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    }
    displayMessage.value.isShown = true
  }
}

function print() {
  const iframeElement = document.getElementById('consent') as HTMLIFrameElement
  iframeElement.contentWindow?.print()
  printed.value = true
}

watch(
  () => filePath.value,
  (newVal) => {
    const hostname = getPartnerHostname(partnerInfo.value)
    consentFile.value = `${hostname}/api/consent/files/${newVal}`
  }
)

// Get active consent preview on previewing consent
if (route.name === 'consentPreview') getActiveConsentPreview()
// On printing consent, set to the template consent file
else if (route.name === 'consentPrint') {
  consentFile.value =
    customer.value.pref_lang == 'english' ? '/consent/v2/adult_eng.pdf' : '/consent/v2/adult_th.pdf'
}

// -------------------------------------------------

// On success consent ------------------------------

const success = ref(false)

async function createConsent() {
  try {
    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // Send consent response
    const body = {
      customer_id: route.query.cid,
      consent_type: 'partner_paper',
      consent_destination: null,
      staff_id: accountAuthStore.id,
    }
    await axios.post('/api/consent/response', body, getCSRFConfig())

    // Preview
    router.push({ name: 'consentPreview', query: route.query })
    setTimeout(() => scrollToBottom(), 500)
    getActiveConsent()
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    }
    displayMessage.value.isShown = true
  } finally {
    setLoading(false)
  }
}

// -------------------------------------------------

// Handle going to previous page
function handleBack() {
  switch (route.name) {
    case 'consentPrint':
      return router.push({ name: 'consentAlternative', query: route.query })
    case 'consentPreview':
      return router.push({ name: 'consentPrint', query: route.query })
  }
}

// Handle going to next page
function handleNext() {
  switch (route.name) {
    case 'consentPrint':
      confirming.value = true
      success.value = true
      break
    case 'consentPreview':
      router.push({ name: 'registerKit', query: route.query })
  }
}
</script>
