<template>
  <Container notitle>
    <Message :displayMessage="displayMessage" />
    <iframe
      v-if="consentFile"
      id="consent"
      :src="`${consentFile}#view=fit`"
      class="tw-w-full tw-h-fit tw-aspect-video"
    ></iframe>
    <div class="tw-mt-6">
      <div class="tw-grid tw-grid-cols-2 tw-gap-6 tw-items-end">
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
      <div class="tw-text-right tw-mt-5">
        <Button
          @click="
            router.push({
              name: 'consentTypes',
              query: { isWithdraw: 1, cid: route.params.id, consentType: consentInfo.consent_type },
            })
          "
          :label="t('action.consentWithdraw')"
          icon="fa-solid fa-times"
          size="large"
          class="c-btn-tri-light"
        />
      </div>
    </div>
  </Container>
  <ConsentWarningDialog
    ref="consentWarningDialog"
    @giveConsent="router.push({ name: 'consentTypes', query: { cid: route.params.id } })"
  />
</template>
<script lang="ts" setup>
import { ref, onMounted } from 'vue'
import axios, { AxiosError } from 'axios'
import dayjs from 'dayjs'

import Message from '@/components/Message.vue'
import Button from '@/components/Button.vue'
import InputBox from '@/components/InputBox.vue'
import Container from '@/components/Container.vue'
import ConsentWarningDialog from '../../register-kit/components/ConsentWarningDialog.vue'

import { IConsentInfo } from '@/types/data'
import { CONSENT_INFO_INIT_STATE } from '@/assets/default'
import { getPartnerHostname } from '@/utils/partner'

defineProps({
  customer_name: { type: String, default: '' },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

const consentInfo = ref<IConsentInfo>({ ...CONSENT_INFO_INIT_STATE })
const consentFile = ref()

// Partner Config Data -----------------------------------

import { usePartner } from '@/composables/partner'
const { getPartnerInfo } = usePartner()

// Consent --------------------------------------------------------

const consentWarningDialog = ref()

async function getConsentInfo() {
  try {
    // Get consent info
    const params = { user_id: route.params.id, test_kit_code: route.params.code }
    const result = await axios.get(`/api/consent/info`, { params })

    // Set consent info
    consentInfo.value = result.data as IConsentInfo
    consentInfo.value.consent_date = dayjs(consentInfo.value.consent_date).format('DD/MM/YYYY')
    // Get partner info
    const partnerInfo = await getPartnerInfo()
    if (!partnerInfo) throw new Error('Partner info not found.') // TODO: localize error message
    const hostname = getPartnerHostname(partnerInfo)
    consentFile.value = `${hostname}/api/consent/files/${result.data.file_path}`
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      if (e.key === 'noActiveConsent') consentWarningDialog.value.visible = true
      displayMessage.value.message = e.message
    } else if (error instanceof Error) {
      displayMessage.value.message = error.message
    } else {
      displayMessage.value.message = t('error.unknown')
    }
    displayMessage.value.isShown = true
  }
}

async function getActiveConsent() {
  try {
    const params = { user_id: route.params.id, test_kit_code: route.params.code }
    await axios.get('/api/consent/is_active', { params })
  } catch (error) {
    console.error(`Error getting active consent: ${error}`)
  }
}

onMounted(() => {
  getConsentInfo()
  getActiveConsent()
})

// ---------------------------------------------------------------
</script>
