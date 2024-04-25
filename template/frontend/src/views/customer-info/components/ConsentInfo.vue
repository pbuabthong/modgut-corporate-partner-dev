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
          @click="router.push({ name: 'consentTypes', query: { isWithdraw: 1, cid: route.params.id } })"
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
  <!-- <Dialog
    v-model:visible="confirming"
    type="warn"
    noLabel="common.cancel"
    yesLabel="common.confirm"
    :disabled="!confirmSent"
    @confirm="withdrawConsent"
  >
    <div class="tw-text-center">
      <div class="tw-mb-6">
        {{ t('instruction.confirmWithdrawConsentByStaff[0]') }}
        <span class="tw-font-medium"
          >{{ accountAuthStore.first_name }} {{ accountAuthStore.last_name }}</span
        ><br />
        {{ t('instruction.confirmWithdrawConsentByStaff[1]') }}
        <span class="tw-font-medium">{{ customer_name }}</span>
        <br />
        {{ t('instruction.confirmWithdrawConsentByStaff[2]') }}
        <br />
        {{ t('instruction.confirmWithdrawConsentByStaff[3]') }}
      </div>
      <div class="tw-mt-6">
        <Checkbox inputId="confirm-sent" v-model="confirmSent" :binary="true" class="tw-mr-2" />
        <label for="confirm-sent" class="tw-mb-0">{{ t('common.confirm') }}</label>
      </div>
    </div>
  </Dialog>
  <Dialog
    v-model:visible="confirming_2"
    type="success"
    noLabel="common.cancel"
    yesLabel="common.save"
    :disabled="!confirmSent"
    @confirm=""
  >
    <div class="tw-text-center">
      <div class="tw-mb-6">
        {{ msgFromBackEnd }}
      </div>
    </div>
    <template #action>
      <div class="tw-flex tw-items-center tw-justify-center tw-gap-2 tw-mt-6">
        <Button
          @click=""
          :label="t('common.close')"
          icon="fa-solid fa-xmark"
          rounded
          buttonType="leftSlash"
          class="c-btn-slate"
        />
      </div>
    </template>
  </Dialog>
  <Dialog
    v-model:visible="success"
    type="success"
    noLabel="common.cancel"
    yesLabel="common.save"
    :disabled="!confirmSent"
    @confirm="router.push({ query: { section: 'info' } })"
  >
    <div class="tw-text-center">
      <div class="tw-mb-6">
        {{ t('success.successWithdrawnConsent') }}
      </div>
    </div>
    <template #action>
      <div class="tw-flex tw-items-center tw-justify-center tw-gap-2 tw-mt-6">
        <Button
          @click="router.push({ query: { section: 'info' } })"
          :label="t('common.close')"
          icon="fa-solid fa-xmark"
          rounded
          buttonType="leftSlash"
          class="c-btn-slate"
        />
      </div>
    </template>
  </Dialog> -->
</template>
<script lang="ts" setup>
import { ref, onMounted, computed } from 'vue'
import axios, { AxiosError } from 'axios'
import dayjs from 'dayjs'

import Message from '@/components/Message.vue'
// import Checkbox from 'primevue/checkbox'
// import Dialog from '@/components/Dialog.vue'
import Button from '@/components/Button.vue'
import InputBox from '@/components/InputBox.vue'
import Container from '@/components/Container.vue'
import ConsentWarningDialog from '../../register-kit/components/ConsentWarningDialog.vue'

// import { accountAuthStore } from '@/stores/auth'
// import { getCSRFConfig } from '@/utils/auth'
import { IConsentInfo } from '@/types/data'
import { CONSENT_INFO_INIT_STATE } from '@/assets/default'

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
// const confirming = ref(false)
// const confirming_2 = ref(false)
// const confirmSent = ref(false)
// const success = ref(false)

// Partner Config Data -----------------------------------

import { usePartner } from '@/composables/partner'
const { partnerInfo } = usePartner()
const hostname = computed(() => location.protocol == 'https:' ? `https://${partnerInfo.value.ext_ip}:8080` : `http://${partnerInfo.value.ext_ip}:8080`)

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
    consentFile.value = `${hostname.value}/api/consent/files/${result.data.file_path}`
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

// Withdraw consent ----------------------------------------------

// const msgFromBackEnd = ref('')

// function toggleWithdrawConsent() {
//   confirming.value = true
// }

// async function withdrawConsent() {
//   try {
//     const body = {
//       customer_id: route.params.id,
//     }
//     const result = await axios.post('/api/consent/consent_withdraw', body, getCSRFConfig())
//     let backEndMsg = result.data.msg_i18n
//     if (backEndMsg == 'success.succssSendingNoti2Customer2WithdrawnConsent') {
//       success.value = true
//     }
//     confirming_2.value = true
//     msgFromBackEnd.value = t(`${backEndMsg}`)
//   } catch (error) {
//     // TODO: Handle error
//     console.log(`Error withdraw consent.`)
//   }
// }

// ---------------------------------------------------------------
</script>
