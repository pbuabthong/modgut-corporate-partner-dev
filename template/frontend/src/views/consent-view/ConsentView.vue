<template>
  <div>
    <iframe id="consent" :src="consentFile" class="tw-w-full tw-aspect-video"></iframe>
    <div class="tw-mt-6">
      <Message v-if="success" severity="success" :closable="false">
        {{ t('success.givenConsent') }}
      </Message>
      <div class="tw-grid tw-grid-cols-2 tw-gap-6">
        <InputBox
          id="consent-number-given"
          :modelValue="consent_info.amount"
          :label="t('title.consentNumberGiven')"
          :disabled="true"
        />
        <InputBox
          id="consent-method"
          :modelValue="consent_info.method"
          :label="t('title.consentMethod')"
          :disabled="true"
        />
        <InputBox
          id="consent-date"
          :modelValue="consent_info.consent_date"
          :label="t('date.consent')"
          :disabled="true"
        />
        <InputBox
          id="consent-advisor"
          :modelValue="consent_info.advisor"
          :label="t('title.consentAdvisor')"
          :disabled="true"
        />
      </div>
    </div>
  </div>
</template>
<script lang="ts" setup>
import Message from 'primevue/message'
import InputBox from '@/components/InputBox.vue'
import { ref, reactive } from 'vue'
import { getFullname } from '@/utils/profile'
import axios from 'axios'
import { useI18n } from 'vue-i18n'
const { t } = useI18n()
import { useRoute } from 'vue-router'
const route = useRoute()
import { IConsentInfo } from '@/types/data'
let consent_info = reactive<IConsentInfo>

const consentFile = ref()
async function getActiveConsent() {
  try {
    const result = await axios({
      method: 'GET',
      url: `/api/consent/info`,
      params: { user_id: route.params.customer_id },
    })
    consent_info = {
      amount: result.data.amount,
      method: result.data.destination,
      consent_date: new Date(result.data.consent_date).toLocaleDateString('en-GB', {
        day: 'numeric',
        month: 'numeric',
        year: 'numeric',
      }),
      advisor: getFullname(result.data.requester),
    }
    // TODO: use env variable replace host:port
    consentFile.value = `http://127.0.0.1:8080/api/consent/files/${result.data.file_path}`
  } catch (error) {
    console.log(error)
    console.log(`Error getting active consent.`)
  }
}
getActiveConsent()
</script>
