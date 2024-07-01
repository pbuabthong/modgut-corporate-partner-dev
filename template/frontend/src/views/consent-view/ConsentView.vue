<template>
  <div>
    <Message v-if="alreadyGiven" severity="warn" :closable="false">
      {{ t('instruction.alreadyGivenConsent') }}
    </Message>
    <Message v-else severity="success" :closable="false">
      {{ t('instruction.givenConsentSuccessful') }}
    </Message>
    <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
      {{ displayMessage.message }}
    </Message>
    <PDFAccordion :consentInfo="consentInfo" :regPartnerInfo="regPartnerInfo" :parentRegPartnerInfo="parentRegPartnerInfo"/>
    <!--  -->
    <!-- <div class="tw-relative sm:tw-block md:tw-hidden">
      <div
        class="tw-w-full tw-aspect-a4 lg:tw-aspect-video tw-bg-black tw-absolute tw-bg-opacity-50 tw-flex tw-items-center tw-justify-center"
      >
        <Button
          :label="t('title.download')"
          icon="fa-solid fa-download"
          size="large"
          class="c-btn-emerald"
          @click="downloadPDF"
        />
      </div>
      <object :data="consentFile" type="application/pdf" width="100%"></object>
    </div> -->
    <!-- <iframe
      id="consent"
      :src="`${consentFile}`"
      class="tw-w-full tw-aspect-a4 lg:tw-aspect-video tw-hidden md:tw-block"
    ></iframe> -->
    <!-- <div class="tw-mt-6">
      <div class="tw-grid sm:tw-grid-cols-2 tw-gap-6">
        <InputBox
          id="consent-number-given"
          :modelValue="consentInfo.amount"
          :label="t('title.consentNumberGiven')"
          :disabled="true"
          readOnly
        />
        <InputBox
          id="consent-method"
          :modelValue="consentInfo.consent_method"
          :label="t('title.consentMethod')"
          :disabled="true"
          readOnly
        />
        <InputBox
          id="consent-date"
          :modelValue="consentInfo.consent_date"
          :label="t('date.consent')"
          :disabled="true"
          readOnly
        />
        <InputBox
          id="consent-advisor"
          :modelValue="consentInfo.consent_requester"
          :label="t('title.consentRequester')"
          :disabled="true"
          readOnly
        />
      </div>
    </div> -->
  </div>
</template>

<script lang="ts" setup>
import { ref } from 'vue'
import axios, { AxiosError } from 'axios'

import { IConsentInfo, IRegPartnerInfo } from '@/types/data'
import { CONSENT_INFO_INIT_STATE, REG_PARTNER_INFO_INIT_STATE } from '@/defaults'

import PDFAccordion from '../consent-view/components/PDFAccordion.vue'
import Accordion from 'primevue/accordion'
import AccordionTab from 'primevue/accordiontab'
import InputBox from '@/components/InputBox.vue'
import Message from 'primevue/message'
import Button from '@/components/Button.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRoute } from 'vue-router'
import dayjs from 'dayjs'
const route = useRoute()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

// Active Consent ------------------------------------

import { useConsent } from '@/composables/consent'
const { getConsentInfo } = useConsent()

const consentInfo = ref<IConsentInfo>({ ...CONSENT_INFO_INIT_STATE })
const regPartnerInfo = ref<IRegPartnerInfo>({ ...REG_PARTNER_INFO_INIT_STATE })
const parentRegPartnerInfo = ref<IRegPartnerInfo>({ ...REG_PARTNER_INFO_INIT_STATE })

const consentFile = ref()
const accordions = ref([
  { title: 'Title 1', icon: '', file_path: undefined },
  { title: 'Title 2', icon: '', file_path: undefined },
  { title: 'Title 3', icon: '', file_path: undefined },
  { title: 'Title 4', icon: '', file_path: undefined },
])

async function getActiveConsent() {
  try {
    const result = await getConsentInfo(Number(route.params.customer_id))
    consentInfo.value = result.consent
    regPartnerInfo.value = result.reg_partner
    parentRegPartnerInfo.value = result.parent_reg_partner
  } catch (error) {
    console.error(error)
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

getActiveConsent()

// Already Given Consent -----------------------------

const alreadyGiven = ref(!!(route.query.given as string))

// ---------------------------------------------------

function downloadPDF() {
  window.open(consentFile.value, '_blank')
}
</script>
