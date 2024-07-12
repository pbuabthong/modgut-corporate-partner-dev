<template>
  <Container notitle>
    <Message :displayMessage="displayMessage" />
    <PDFAccordion
      v-if="!displayMessage.isShown"
      :consentInfo="consentInfo"
      :regPartnerInfo="regPartnerInfo"
      :parentRegPartnerInfo="parentRegPartnerInfo"
      :isDifferentAffiliate="isDifferentAffiliate"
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

import PDFAccordion from '../../consent-view/components/PDFAccordion.vue'
import Message from '@/components/Message.vue'
import Container from '@/components/Container.vue'
import ConsentWarningDialog from '../../register-kit/components/ConsentWarningDialog.vue'

defineOptions({ inheritAttrs: false })

const props = defineProps({
  customer_name: { type: String, default: '' },
  isDifferentAffiliate: { type: Boolean, default: true },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

// Consent --------------------------------------------------------

import { useConsent } from '@/composables/consent'
const { getConsentInfo } = useConsent()

import { IConsentInfo, IRegPartnerInfo } from '@/types/data'
import { CONSENT_INFO_INIT_STATE, REG_PARTNER_INFO_INIT_STATE } from '@/defaults'

const consentInfo = ref<IConsentInfo>({ ...CONSENT_INFO_INIT_STATE })
const regPartnerInfo = ref<IRegPartnerInfo>({ ...REG_PARTNER_INFO_INIT_STATE })
const parentRegPartnerInfo = ref<IRegPartnerInfo>({ ...REG_PARTNER_INFO_INIT_STATE })

const consentWarningDialog = ref()

async function getActiveConsent() {
  try {
    const result = await getConsentInfo(Number(route.params.id as string), route.params.code as string)

    consentInfo.value = result.consent
    regPartnerInfo.value = route.name === 'kitInfo' ? REG_PARTNER_INFO_INIT_STATE : result.reg_partner
    parentRegPartnerInfo.value = route.name === 'kitInfo' ? REG_PARTNER_INFO_INIT_STATE : result.parent_reg_partner
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      if (e.key === 'noActiveConsent' && !props.isDifferentAffiliate)
        consentWarningDialog.value.visible = true
      displayMessage.value.message = e.message
    } else if (error instanceof Error) {
      displayMessage.value.message = error.message
    } else {
      displayMessage.value.message = t('error.unknown')
    }
    displayMessage.value.isShown = true
  }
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
