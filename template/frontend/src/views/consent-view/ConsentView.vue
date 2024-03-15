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
        />
        <InputBox
          id="consent-method"
          :modelValue="consentInfo.consent_destination"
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
          :modelValue="consentInfo.requester"
          :label="t('title.consentRequester')"
          :disabled="true"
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

import InputBox from '@/components/InputBox.vue'
import Message from 'primevue/message'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRoute } from 'vue-router'
import dayjs from 'dayjs'
const route = useRoute()

const consentInfo = ref<IConsentInfo>({ ...CONSENT_INFO_INIT_STATE })
const consentFile = ref()

// Active Consent ------------------------------------

async function getActiveConsent() {
  try {
    const result = await axios({
      method: 'GET',
      url: `/api/consent/info`,
      params: { user_id: route.params.customer_id },
    })
    consentInfo.value = {
      amount: result.data.amount,
      consent_date: dayjs(result.data.consent_date).format('DD/MM/YYYY'),
      consent_destination: result.data.destination,
      type: result.data.type,
      requester: result.data.requester,
    }
    consentFile.value = `${import.meta.env.VITE_WEB_URL}/api/consent/files/${result.data.file_path}`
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
