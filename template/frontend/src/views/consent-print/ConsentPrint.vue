<template>
  <div>
    <div class="tw-flex tw-justify-between tw-items-center tw-mb-6">
      <Button
        @click="handleBack"
        buttonType="leftSlash"
        :label="t('common.previous')"
        icon="fa-solid fa-caret-left"
        rounded
        class="c-btn-slate"
      />
      <Button
        @click="print()"
        :label="t('common.print')"
        size="large"
        icon="fa-solid fa-print"
        class="c-btn-pri"
      />
      <Button
        @click="handleNext"
        buttonType="rightSlash"
        :label="t('common.next')"
        icon="fa-solid fa-caret-right"
        rounded
        :disabled="enableGoingNext"
        class="c-btn-pri"
      />
    </div>
    <iframe id="consent" :src="consentFile" class="tw-w-full tw-aspect-video"></iframe>
    <div v-if="route.name === 'consentPreview'" class="tw-mt-6">
      <Message v-if="success" severity="success" :closable="false">
        {{ t('success.givenConsent') }}
      </Message>
      <div class="tw-grid sm:tw-grid-cols-2 tw-grid-cols-1 tw-gap-6">
        <InputBox
          id="consent-number-given"
          :modelValue="info.amount"
          :label="t('title.consentNumberGiven')"
          :disabled="true"
        />
        <InputBox
          id="consent-method"
          :modelValue="info.consent_destination"
          :label="t('title.consentType')"
          :disabled="true"
        />
        <InputBox
          id="consent-date"
          :modelValue="info.consent_date"
          :label="t('date.consent')"
          :disabled="true"
        />
        <InputBox
          id="consent-advisor"
          :modelValue="getFullname(info.requester)"
          :label="t('title.consentRequester')"
          :disabled="true"
        />
      </div>
      <div class="tw-text-right tw-mt-6">
        <Button
          @click=""
          :label="t('title.consentWithdraw')"
          icon="fa-solid fa-times"
          size="large"
          class="c-btn-tri-light"
        />
      </div>
    </div>
    <Dialog
      v-model:visible="confirming"
      type="warning"
      noLabel="common.cancel"
      yesLabel="common.save"
      :disabled="!confirmSent"
      @confirm="preview"
    >
      <div class="tw-text-center">
        <div class="tw-mb-6">
          {{ t('instruction.confirmConsent[0]') }}
          <span class="tw-font-medium">// TODO: Foo Bar</span><br />
          {{ t('instruction.confirmConsent[1]') }}<br />
          <div class="tw-font-medium tw-text-lg tw-my-3">// TODO: John Smith</div>
          {{ t('instruction.confirmConsent[2]') }}
        </div>
        <div class="tw-text-slate-500">{{ t('instruction.confirmConsent[3]') }}</div>
        <div class="tw-mt-6">
          <Checkbox inputId="confirm-sent" v-model="confirmSent" :binary="true" class="tw-mr-2" />
          <label for="confirm-sent" class="tw-mb-0">{{ t('common.confirm') }}</label>
        </div>
      </div>
    </Dialog>
  </div>
</template>
<script lang="ts" setup>
import { computed, reactive, ref } from 'vue'

import Message from 'primevue/message'
import Checkbox from 'primevue/checkbox'
import Dialog from '@/components/Dialog.vue'
import Button from '@/components/Button.vue'
import InputBox from '@/components/InputBox.vue'

import { getFullname } from '@/utils/profile'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

// States
const confirming = ref(false)
const printed = ref(false)
const enableGoingNext = computed(() => route.name === 'consentPrint' && !printed.value)

// TODO: Retreive from API
import { CONSENT_INFO_INITIATE_STATE } from '@/assets/default'
const consentFile = ref()
const info = reactive<IConsentInfo>(CONSENT_INFO_INITIATE_STATE)
if (route.name === 'consentPreview') {
  consentFile.value = '/consent/adult_th.pdf'
  // TODO: Retrieve consent info
} else if (route.name === 'consentPrint') {
  consentFile.value = '/consent/adult_th.pdf'
}

// Confirmation Modal
const confirmSent = ref(false)

// Print consent
function print() {
  const iframeElement = document.getElementById('consent') as HTMLIFrameElement
  iframeElement.contentWindow?.print()
  printed.value = true
}

// On success consent
import { scrollToBottom } from '@/utils/screen'
import { IConsentInfo } from '@/types/data'
const success = ref(false)
function preview() {
  router.push({ name: 'consentPreview' })
  setTimeout(() => scrollToBottom(), 500)
}

// Handle going to previous page
function handleBack() {
  switch (route.name) {
    case 'consentPrint':
      return router.push({ name: 'consentAlternative' })
    case 'consentPreview':
      return router.push({ name: 'consentPrint' })
  }
}

// Handle going to next page
function handleNext() {
  switch (route.name) {
    case 'consentPrint':
      confirming.value = true
      success.value = true
      break
    case 'consentPreview':
      router.push({ name: 'registerKit' })
  }
}
</script>
