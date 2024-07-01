<template>
  <Container notitle>
    <Message :displayMessage="displayMessage" />
    <Accordion :activeIndex="0" expandIcon="pi pi-chevron-up">
      <AccordionTab v-for="consent in consentInfo">
        <template #header>
          <div class="tw-flex tw-justify-between tw-w-full">
            <div class="tw-flex tw-items-center" v-if="consent">
              <p :class="consent.accordion.icon" class="tw-w-10"></p>
              <p>{{ t(consent.accordion.titleI18N) }}</p>
              <!-- <p class="fa-solid fa-circle-check tw-w-10 tw-text-emerald-500"></p> -->
            </div>
            <Button
              :label="t('title.download')"
              icon="fa-solid fa-download"
              size="large"
              class="c-btn-pri tw-mr-4"
            />
          </div>
        </template>
        <iframe
          id="consent"
          :src="consent?.file_path"
          class="tw-w-full tw-aspect-a4 lg:tw-aspect-video tw-hidden md:tw-block"
        ></iframe>
        <div class="tw-mt-6">
      <div class="tw-grid tw-grid-cols-2 tw-gap-6 tw-items-end">
        <InputBox
          id="consent-number-given"
          :modelValue="consent?.amount"
          :label="t('title.consentNumberGiven')"
          :disabled="true"
          readOnly
        />
        <InputBox
          id="consent-method"
          :modelValue="consent?.consent_method"
          :label="t('title.consentMethod')"
          :disabled="true"
          readOnly
        />
        <InputBox
          id="consent-date"
          :modelValue="consent?.consent_date"
          :label="t('date.consent')"
          :disabled="true"
          readOnly
        />
        <InputBox
          id="consent-advisor"
          :modelValue="consent?.consent_requester"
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
              query: { isWithdraw: 'true', cid: route.params.id },
            })
          "
          :label="t('action.consentWithdraw')"
          icon="fa-solid fa-times"
          size="large"
          class="c-btn-tri-light"
        />
      </div>
    </div>
      </AccordionTab>
    </Accordion>
    <!-- <iframe
      v-if="consentFile"
      id="consent"
      :src="`${consentFile}#view=fit`"
      class="tw-w-full tw-h-fit tw-aspect-a4 lg:tw-aspect-video"
    ></iframe> -->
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

import Accordion from 'primevue/accordion'
import AccordionTab from 'primevue/accordiontab'
import Message from '@/components/Message.vue'
import Button from '@/components/Button.vue'
import InputBox from '@/components/InputBox.vue'
import Container from '@/components/Container.vue'
import ConsentWarningDialog from '../../register-kit/components/ConsentWarningDialog.vue'

import { IConsentInfo } from '@/types/data'
import { CONSENT_INFO_INIT_STATE } from '@/defaults'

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

const consentInfo = ref<IConsentInfo>({ ...CONSENT_INFO_INIT_STATE })
const consentFile = ref()

// Consent --------------------------------------------------------

const consentWarningDialog = ref()

async function getConsentInfo() {
  try {
    // Get consent info
    const params = { user_id: route.params.id, test_kit_code: route.params.code }
    const result = await axios.get(`/api/consent/info`, { params })

    // Set consent info
    consentInfo.value = result.data as IConsentInfo
    consentInfo.value.consent.file_path = `${window.location.origin}/api/consent/files/${consentInfo.value.consent.file_path}`
    console.log(consentInfo.value)

    // consentInfo.value.consent_date = dayjs(consentInfo.value.consent_date).format('DD/MM/YYYY')
    // consentFile.value = `${window.location.origin}/api/consent/files/${result.data.file_path}`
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
