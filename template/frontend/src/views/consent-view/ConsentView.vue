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
    <PDFAccordion
      :consentInfo="consentInfo"
      :regPartnerInfo="regPartnerInfo"
      :parentRegPartnerInfo="parentRegPartnerInfo"
      :isLoading="isLoading"
    />
  </div>
</template>

<script lang="ts" setup>
import { ref } from 'vue'
import { AxiosError } from 'axios'

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading()

import { IConsentInfo, IRegPartnerInfo } from '@/types/data'
import { CONSENT_INFO_INIT_STATE, REG_PARTNER_INFO_INIT_STATE } from '@/defaults'

import PDFAccordion from '../consent-view/components/PDFAccordion.vue'
import Message from 'primevue/message'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRoute } from 'vue-router'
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

async function getActiveConsent() {
  try {
    setLoading(true)
    const result = await getConsentInfo(Number(route.params.customer_id))
    console.log(result);
    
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
  } finally {
    setLoading(false)
  }
}

getActiveConsent()

// Already Given Consent -----------------------------

const alreadyGiven = ref(!!(route.query.given as string))

// ---------------------------------------------------
</script>
