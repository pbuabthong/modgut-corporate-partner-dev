<template>
  <div>
    <Message v-if="alreadyGiven" severity="warn" :closable="false">
      {{ t('instruction.alreadyGivenConsent') }}
    </Message>
    <iframe id="consent" :src="consentFile" class="tw-w-full tw-aspect-video"></iframe>
    <div class="tw-mt-6">
      <div class="tw-grid tw-grid-cols-2 tw-gap-6">
        <InputBox
          id="consent-number-given"
          :modelValue="consentInfo.amount"
          :label="t('title.consentNumberGiven')"
          :disabled="true"
          readOnly
        />
        <InputBox
          id="consent-method"
          :modelValue="consentInfo.consent_type"
          :label="t('title.consentType')"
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
    </div>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'
import axios from 'axios'

import { IConsentInfo } from '@/types/data'
import { CONSENT_INFO_INIT_STATE } from '@/assets/default'
import { getPartnerHostname } from '@/utils/partner'

import InputBox from '@/components/InputBox.vue'
import Message from 'primevue/message'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRoute } from 'vue-router'
import dayjs from 'dayjs'
const route = useRoute()

const consentInfo = ref<IConsentInfo>({ ...CONSENT_INFO_INIT_STATE })
const consentFile = ref()

// Partner Config Data -----------------------------------

import { usePartner } from '@/composables/partner'
const { getPartnerInfo } = usePartner()

// Active Consent ------------------------------------

async function getActiveConsent() {
  try {
    const result = await axios({
      method: 'GET',
      url: `/api/consent/info`,
      params: { user_id: route.params.customer_id },
    })
    consentInfo.value = result.data as IConsentInfo
    consentInfo.value.consent_date = dayjs(consentInfo.value.consent_date).format('DD/MM/YYYY')
    // Get partner info
    const partnerInfo = await getPartnerInfo()
    if (!partnerInfo) throw new Error('Partner info not found.') // TODO: localize error message
    const hostname = getPartnerHostname(partnerInfo)
    consentFile.value = `${hostname}/api/consent/files/${result.data.file_path}`
  } catch (error) {
    console.log(error)
    console.log(`Error getting active consent.`)
  }
}

getActiveConsent()

// ---------------------------------------------------

// Already Given Consent -----------------------------

const alreadyGiven = ref(!!(route.query.given as string))

// ---------------------------------------------------
</script>
