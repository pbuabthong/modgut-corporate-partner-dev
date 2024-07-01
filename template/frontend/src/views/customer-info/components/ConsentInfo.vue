<template>
  <Container notitle>
    <Message :displayMessage="displayMessage" />
    <PDFAccordion
      :consentInfo="consentInfo"
      :regPartnerInfo="regPartnerInfo"
      :parentRegPartnerInfo="parentRegPartnerInfo"
      :isLoading="isLoading"
    />
  </Container>
  <ConsentWarningDialog
    ref="consentWarningDialog"
    @giveConsent="router.push({ name: 'consentTypes', query: { cid: route.params.id } })"
  />
</template>
<script lang="ts" setup>
import { ref, onMounted } from 'vue'
import axios, { AxiosError } from 'axios'

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading()

import PDFAccordion from '../../consent-view/components/PDFAccordion.vue'
import Message from '@/components/Message.vue'
import Container from '@/components/Container.vue'
import ConsentWarningDialog from '../../register-kit/components/ConsentWarningDialog.vue'

import { IConsentInfo, IRegPartnerInfo } from '@/types/data'
import { CONSENT_INFO_INIT_STATE, REG_PARTNER_INFO_INIT_STATE } from '@/defaults'

defineOptions({ inheritAttrs: false })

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

import { useConsent } from '@/composables/consent'
const { getConsentInfo } = useConsent()

const consentInfo = ref<IConsentInfo>({ ...CONSENT_INFO_INIT_STATE })
const regPartnerInfo = ref<IRegPartnerInfo>({ ...REG_PARTNER_INFO_INIT_STATE })
const parentRegPartnerInfo = ref<IRegPartnerInfo>({ ...REG_PARTNER_INFO_INIT_STATE })

// Consent --------------------------------------------------------

const consentWarningDialog = ref()

async function getActiveConsent() {
  try {
    setLoading(true)
    const result = await getConsentInfo(Number(route.params.id))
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
  // try {

  // // Get consent info
  // const params = { user_id: route.params.id, test_kit_code: route.params.code }
  // const result = await axios.get(`/api/consent/info`, { params })

  // // Set consent info
  // consentInfo.value = result.data as IConsentInfo
  // consentInfo.value.consent.file_path = `${window.location.origin}/api/consent/files/${consentInfo.value.consent.file_path}`
  // console.log(consentInfo.value)

  // // consentInfo.value.consent_date = dayjs(consentInfo.value.consent_date).format('DD/MM/YYYY')
  // // consentFile.value = `${window.location.origin}/api/consent/files/${result.data.file_path}`
  // } catch (error) {
  //   console.error(error)
  //   displayMessage.value.severity = 'error'
  //   if (error instanceof AxiosError) {
  //     const e = getResponseErrorMessage(error)
  //     if (e.key === 'noActiveConsent') consentWarningDialog.value.visible = true
  //     displayMessage.value.message = e.message
  //   } else if (error instanceof Error) {
  //     displayMessage.value.message = error.message
  //   } else {
  //     displayMessage.value.message = t('error.unknown')
  //   }
  //   displayMessage.value.isShown = true
  // }
}

async function getIsActiveConsent() {
  try {
    const params = { user_id: route.params.id, test_kit_code: route.params.code }
    await axios.get('/api/consent/is_active', { params })
  } catch (error) {
    console.error(`Error getting active consent: ${error}`)
  }
}

onMounted(() => {
  getActiveConsent()
  getIsActiveConsent()
})

// ---------------------------------------------------------------
</script>
