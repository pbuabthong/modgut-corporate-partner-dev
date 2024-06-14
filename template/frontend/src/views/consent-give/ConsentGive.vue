<template>
  <div>
    <Message
      v-if="i18n.global.locale.value != consentPlainText && prefLang"
      severity="warn"
      :closable="false"
    >
      {{ t('instruction.warningWhileChangeLocaleOnConsent[0]') }}{{ t(`common.${prefLang}`)
      }}{{ t('instruction.warningWhileChangeLocaleOnConsent[1]') }}
    </Message>
    <p
      class="tw-font-bold tw-text-2xl tw-my-6 tw-text-left md:tw-text-center"
      v-html="getTitle"
      v-if="consentPlainText"
    ></p>
    <div v-if="consentPlainText">
      <div v-if="is_minor_customer">
        <MinorPermissionPlainText v-if="!is_partner_customer" :consent-plain-text="consentPlainText" />
        <hr v-if="!is_partner_customer && !parent_is_partner_customer" class="tw-my-10" />
        <PermissionPlaintext v-if="!parent_is_partner_customer" :consent-plain-text="consentPlainText" />
        <hr v-if="!parent_is_partner_customer && !is_active" class="tw-my-10" />
        <MinorConsentPlainText v-if="!is_active" :consent-plain-text="consentPlainText" />
      </div>
      <div v-else>
        <PermissionPlaintext v-if="!is_partner_customer" :consent-plain-text="consentPlainText" />
        <hr v-if="!is_partner_customer && !is_active" class="tw-my-10" />
        <ConsentPlainText v-if="!is_active" :consent-plain-text="consentPlainText" />
      </div>
    </div>
    <hr class="tw-my-10" />
    <div class="tw-mt-6">
      <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
        {{ displayMessage.message }}
      </Message>
      <div class="tw-my-6 tw-flex">
        <Checkbox
          inputId="confirm-sent"
          v-model="confirmSent"
          :disabled="displayMessage.isShown && displayMessage.severity == 'error'"
          :binary="true"
          class="tw-mr-2"
        />
        <label :class="{ 'tw-font-bold': confirmSent }" for="confirm-sent" class="tw-mb-0">
          {{ getCheckBox }}
        </label>
      </div>
      <div class="tw-grid sm:tw-grid-cols-2 tw-grid-cols-1 tw-gap-6">
        <InputBox
          id="consent-date"
          :modelValue="preFillConsent.consent_date"
          :label="t('date.consent')"
          :disabled="true"
        />
        <InputBox
          id="consent-giver"
          :modelValue="preFillConsent.consent_giver"
          :label="t('title.sign')"
          :disabled="true"
        />
      </div>
      <div class="tw-text-right tw-mt-6">
        <CButton
          @click="handleConsentAndPermission"
          :label="t('action.consentGive')"
          icon="fa-solid fa-check"
          size="large"
          :isLoading="isLoading"
          :disabled="isLoading || !confirmSent"
          class="c-btn-emerald tw-w-full md:tw-w-fit"
        />
      </div>
    </div>
    <!-- Dialiog: Close Success or already have consent messgage then redirect to view consent -->
    <Dialog
      v-model:visible="responseDialog"
      type="success"
      noLabel="common.cancel"
      yesLabel="common.save"
      :disabled="!confirmSent"
      @confirm="viewConsent"
    >
      <div class="tw-text-center">
        <div class="tw-mb-6">
          {{ responseMessage }}
        </div>
      </div>
      <template #action>
        <div class="tw-flex tw-items-center tw-justify-center tw-gap-2 tw-mt-6">
          <CButton
            @click="viewConsent(false)"
            :label="t('common.close')"
            icon="fa-solid fa-xmark"
            rounded
            buttonType="leftSlash"
            class="c-btn-slate"
          />
        </div>
      </template>
    </Dialog>
  </div>
  <div
    v-if="visible"
    class="tw-fixed tw-bottom-0 tw-py-3 tw-left-0 tw-w-full tw-flex tw-justify-center tw-bg-white tw-shadow tw-bg-opacity-60"
  >
    <button
      @click="scrollToBottom()"
      class="tw-bg-white tw-border-2 tw-border-slate-200 tw-rounded-full tw-w-full tw-m-2 tw-py-3 tw-relative tw-flex tw-items-center"
    >
      <div class="tw-w-full">
        <p class="tw-font-medium tw-text-base">{{ t('action.scrollToBottom') }}</p>
      </div>
      <div class="tw-w-full tw-absolute tw-text-right">
        <i class="pi pi-angle-down tw-mr-3 tw-mt-1 tw-text-base"></i>
      </div>
    </button>
  </div>
</template>
<script lang="ts" setup>
import { ref, onMounted, onBeforeMount, computed } from 'vue'
import axios, { AxiosError } from 'axios'

import Message from 'primevue/message'
import Checkbox from 'primevue/checkbox'
import Dialog from '@/components/Dialog.vue'
import CButton from '@/components/Button.vue'
import InputBox from '@/components/InputBox.vue'
import MinorConsentPlainText from '../consent-give/components/MinorConsentPlainText.vue'
import ConsentPlainText from '../consent-give/components/ConsentPlainText.vue'
import MinorPermissionPlainText from '../consent-give/components/MinorPermissionPlainText.vue'
import PermissionPlaintext from '../consent-give/components/PermissionPlainText.vue'

import { getCSRFConfig } from '@/utils/auth'
import { getFullname } from '@/utils/profile'
import { scrollToBottom } from '@/utils/screen'

import i18n from '@/i18n'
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

// States ------------------------------------

// const confirm = ref(false)
const responseDialog = ref(false)
const consentPlainText = ref()
const consent_giver = ref('')

const is_active = ref()
const is_partner_customer = ref()
const is_minor_customer = ref()
const parent_is_partner_customer = ref()
const ws_token = ref('')
const customer_id = ref('')
const parent_id = ref()
const staff_id = ref('')
const consent_destination = ref('')
const consent_type = ref('')
const preFillConsent = ref({
  consent_date: new Date().toLocaleDateString('en-GB', {
    day: 'numeric',
    month: 'numeric',
    year: 'numeric',
  }),
  consent_giver: consent_giver,
})

// On success consent
const success = ref(false)

// Customer's pref language
const prefLang = ref()

// Decrypt URL -------------------------------

async function decryptURL() {
  displayMessage.value.isShown = false
  try {
    const params = {
      params: {
        uidb64: route.params.uidb64,
        pidb64: route.params.pidb64,
        token: route.params.token,
        contact: route.params.contact,
        consent_type: route.params.consent_type,
        staff_id: route.params.staff_id,
        ws_token: route.params.ws_token,
        is_minor_customer: route.params.is_minor_customer,
        is_active: route.params.is_active,
        is_partner_customer: route.params.is_partner_customer,
        parent_is_partner_customer: route.params.parent_is_partner_customer,
      },
    }

    const result = await axios.get(`/api/consent/response`, params)

    console.log(result.data);
    


    is_active.value = result.data.is_active === 'False' ? false : true
    is_partner_customer.value = result.data.is_partner_customer === 'False' ? false : true
    is_minor_customer.value = result.data.is_minor_customer === 'False' ? false : true
    parent_is_partner_customer.value = result.data.parent_is_partner_customer === 'False' ? false : true
    customer_id.value = result.data.uid
    parent_id.value = result.data.pid

    console.log(is_active.value, is_partner_customer.value, is_minor_customer.value, parent_is_partner_customer.value);
    
    
    consent_destination.value = result.data.contact
    consent_type.value = result.data.consent_type
    staff_id.value = result.data.staff_id
    consent_giver.value = getFullname(result.data.customer_info)
    consentPlainText.value = result.data.customer_info.pref_lang == 'english' ? 'en' : 'th'

    // Set locale in localStorage based on customer's preferred language
    prefLang.value = result.data.customer_info.pref_lang
    const locale = result.data.customer_info.pref_lang === 'english' ? 'en' : 'th'
    localStorage.setItem('locale', locale)

    ws_token.value = result.data.ws_token
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      if (e.key === 'alreadyHaveActiveConsent') {
        customer_id.value = error.response?.data.uid
        return viewConsent(true)
      }
      displayMessage.value.message = e.message
    } else {
      displayMessage.value.message = t('error.getConsentInfo')
    }
    displayMessage.value.isShown = true
  }
}

async function initialGetCustomerInfo() {
  await decryptURL()
}

function viewConsent(given: boolean) {
  router.push({
    name: 'viewCustomerConsent',
    params: { customer_id: customer_id.value },
    query: { given: given ? 1 : undefined },
  })
}

// Confirmation -------------------------------

const confirmSent = ref(false)

// Give consent ------------------------------

const responseMessage = ref('')

async function createConsent() {
  try {
    // Reset display message
    displayMessage.value.isShown = false

    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // Send consent response
    const body = {
      customer_id: customer_id.value,
      consent_type: consent_type.value,
      consent_destination: consent_destination.value,
      staff_id: staff_id.value,
      ws_token: ws_token.value,
    }
    const result = await axios.post('/api/consent/response', body, getCSRFConfig())

    // Display success message
    let responseMessageI18n = result.data.message_i18n
    success.value = responseMessageI18n == 'success.givenConsent'
    responseDialog.value = true
    responseMessage.value = t(`${responseMessageI18n}`)

    // remove localStorage
    if (localStorage.getItem('changeLocaleOnConsentPage')) {
      localStorage.removeItem('changeLocaleOnConsentPage')
    }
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

async function createPermission() {
  try {
    // Reset display message
    displayMessage.value.isShown = false

    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)
    
    // const body = {
    //   customer_id: customer_id.value,
    //   parent_id: parent_id.value,
    //   permission_method: consent_type.value,
    //   permission_destination: consent_destination.value,
    // }
    // const result = await axios.put('/api/partner-customer/permission', body, getCSRFConfig())

    // Display success message
    // let responseMessageI18n = result.data.message_i18n
    // success.value = responseMessageI18n == 'success.givenConsent'
    // responseDialog.value = true
    // responseMessage.value = t(`${responseMessageI18n}`)

    // remove localStorage
    if (localStorage.getItem('changeLocaleOnConsentPage')) {
      localStorage.removeItem('changeLocaleOnConsentPage')
    }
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

onBeforeMount(async () => {
  await initialGetCustomerInfo()

  if (localStorage.getItem('locale') != i18n.global.locale.value) {
    if (!localStorage.getItem('changeLocaleOnConsentPage')) {
      i18n.global.locale.value = consentPlainText.value
    }
    localStorage.setItem('changeLocaleOnConsentPage', '1')
  } else {
    localStorage.setItem('changeLocaleOnConsentPage', '0')
  }

  // remove localstorage on closing tab event
  window.addEventListener('beforeunload', function () {
    if (localStorage.getItem('changeLocaleOnConsentPage')) {
      localStorage.removeItem('changeLocaleOnConsentPage')
    }
  })
})

// -------------------------------------------

// handle consent and permission

async function handleConsentAndPermission() {
  // existing customer
  if (!is_active.value && !is_partner_customer.value) {
    await createConsent()
    await createPermission()
  } else if (is_active.value && !is_partner_customer.value) {
    await createPermission()
  }
  // new customer
  else if (!is_active.value && is_partner_customer.value) {
    await createConsent()
  }
}

// -------------------------------------------

const visible = ref(true)

const handleScroll = () => {
  const scrollHeight = document.documentElement.scrollHeight
  const scrollTop = document.documentElement.scrollTop
  const clientHeight = document.documentElement.clientHeight

  if (Math.ceil(scrollTop + clientHeight) >= scrollHeight) {
    visible.value = false
  } else {
    visible.value = true
  }
}

const getTitle = computed(() => {
  if (is_active.value && !is_partner_customer.value) {
    return t('title.registrationAndConsent[0]')
  } else if (!is_active.value && !is_partner_customer.value) {
    return `${t('title.registrationAndConsent[0]')} ${t('title.registrationAndConsent[1]')} ${t(
      'title.registrationAndConsent[2]'
    )}`
  } else if (!is_active.value && is_partner_customer.value) {
    return t('title.registrationAndConsent[2]')
  }
  return ''
})

const getCheckBox = computed(() => {
  if (is_active.value && !is_partner_customer.value) {
    return t('instruction.confirmConsentByCustomer[1]')
  } else if (!is_active.value && !is_partner_customer.value) {
    return t('instruction.confirmConsentByCustomer[2]')
  } else if (!is_active.value && is_partner_customer.value) {
    return t('instruction.confirmConsentByCustomer[0]')
  }
  return ''
})

onMounted(() => {
  window.addEventListener('scroll', handleScroll)
})
</script>
