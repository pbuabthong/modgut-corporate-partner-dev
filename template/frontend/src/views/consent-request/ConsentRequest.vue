<template>
  <div>
    <div class="tw-flex tw-flex-col xl:tw-flex-row">
      <Header
        :title="route.query.isWithdraw ? t('title.withdrawConsent') : t('title.consent')"
        :icon="detail.icon"
      >
        <template #subtitle>
          {{
            route.query.isWithdraw
              ? t('instruction.fillInWithdrawCosentChannel[0]')
              : t('instruction.fillInCosentChannel[0]')
          }}
          <span class="tw-font-medium tw-underline tw-lowercase">{{ detail.channel }}</span>
          {{
            route.query.isWithdraw
              ? t('instruction.fillInWithdrawCosentChannel[1]')
              : t('instruction.fillInCosentChannel[1]')
          }}
        </template>
      </Header>
      <div class="tw-mr-0 tw-ml-auto tw-mt-6 xl:tw-mt-0">
        <CurrentRegistrationInfo linebreak />
      </div>
    </div>
    <br />
    <div class="xl:tw-my-16 tw-my-6 xl:tw-w-1/3 lg:tw-w-2/3 tw-w-full tw-mx-auto">
      <InputBox
        id="destination"
        v-model="destination"
        :label="detail.channel"
        :type="detail.type"
        :mask="detail.mask"
        :placeholder="detail.placeholder"
        :helpText="
          route.query.isWithdraw
            ? t('instruction.onlyForWithdrawConsentSending')
            : t('instruction.onlyForConsentSending')
        "
        :invalid="state.invalid"
        required
        @onPressEnter="() => !isLoading && handleConsentRequest"
      />
      <div class="tw-text-right tw-mt-3">
        <Button
          @click="handleConsentRequest"
          :label="buttonConfig.label + (resendCounter ? ` [${resendCounter}]` : '')"
          :icon="buttonConfig.icon"
          size="large"
          :isLoading="isLoading"
          :disabled="isLoading || !!resendCounter"
          class="c-btn-pri c-btn-border-thick sm:tw-w-auto tw-w-full"
        />
      </div>
      <div v-if="displayMessage.isShown" class="tw-mt-6">
        <Message :severity="displayMessage.severity" :closable="false">
          {{ displayMessage.message }}
        </Message>
      </div>
      <div class="tw-mt-6 tw-text-center">
        <span v-if="nextCounter" class="tw-text-slate-500">
          {{ t('instruction.waitForConsentResponse', { counter: nextCounter }) }}
        </span>
        <span
          v-else
          @click="openConfirmConsentedDialog"
          :class="{ 'tw-hidden': (!state.sent || !state.success) && hiddenNextButton }"
          class="c-btn-slate-text"
        >
          {{ t('instruction.confirmConsented') }}
          <i class="fa-solid fa-chevron-right"></i>
        </span>
      </div>
      <hr class="tw-mt-6 tw-mb-12" />
      <div
        v-if="state.success || state.failCount > 1"
        class="tw-flex tw-justify-center tw-gap-3 sm:tw-flex-row tw-flex-col"
      >
        <Button
          v-if="!state.alternative"
          @click="state.alternative = true"
          buttonType="rightSlash"
          :label="t('title.consentCantReceive')"
          icon="fa-solid fa-circle-exclamation"
          rounded
          class="c-btn-amber tw-capitalize"
          showTextOnSM
        />
        <template v-else>
          <Button
            @click="changeChannel"
            buttonType="leftSlash"
            :label="detail.change"
            :icon="detail.changeIcon"
            rounded
            class="c-btn-pri tw-capitalize"
            showTextOnSM
          />
          <Button
            @click="router.push({ name: 'consentAlternative', query: route.query })"
            buttonType="rightSlash"
            :label="detail.cant"
            icon="fa-solid fa-circle-exclamation"
            rounded
            class="c-btn-amber tw-capitalize"
            showTextOnSM
          />
        </template>
      </div>
      <!-- Instruction -->
      <div class="tw-mt-12 tw-bg-slate-100 tw-p-6 tw-rounded-lg">
        <div class="tw-font-medium tw-mb-3">
          {{
            route.query.isWithdraw
              ? t('instruction.requestWithdrawConsent[0]')
              : t('instruction.requestConsent[0]')
          }}
        </div>
        <ol class="tw-list-decimal tw-pl-6">
          <li v-for="index in 3" class="tw-py-1">
            {{
              route.query.isWithdraw
                ? t(`instruction.requestWithdrawConsent[${index}]`)
                : t(`instruction.requestConsent[${index}]`)
            }}
          </li>
        </ol>
        <div class="tw-text-slate-500 tw-mt-3 tw-flex tw-items-center tw-gap-3">
          <i class="fa-solid fa-info-circle"></i>
          {{
            route.query.isWithdraw
              ? t('instruction.requestWithdrawConsent[4]')
              : t('instruction.requestConsent[4]')
          }}
        </div>
      </div>
    </div>
    <div class="tw-flex tw-justify-between tw-items-center">
      <Button
        @click="router.go(-1)"
        buttonType="leftSlash"
        :label="t('common.previous')"
        icon="fa-solid fa-caret-left"
        rounded
        class="c-btn-slate"
      />
    </div>
    <ReceivedDialog :receivedNotify="receivedNotify" />
    <ConfirmConsentedDialog ref="confirmConsentedDialog" @confirm="confirmConsented" />
  </div>
</template>
<script lang="ts" setup>
import { computed, reactive, ref, watch } from 'vue'

import Header from '@/components/Header.vue'
import Button from '@/components/Button.vue'
import InputBox from '@/components/InputBox.vue'
import Message from 'primevue/message'
import ReceivedDialog from './components/ReceivedDialog.vue'
import ConfirmConsentedDialog from './components/ConfirmConsentedDialog.vue'
import CurrentRegistrationInfo from '@/views/register/components/CurrentRegistrationInfo.vue'

import { ConsentChannel, InputBoxType } from '@/types'
// import { IConsentNotify } from '@/types/data'

import {
  EMAIL_PLACEHOLDER,
  MOBILE_MASK,
  MOBILE_PLACEHOLDER,
  INITIAL_DISPLAY_STATE,
} from '@/assets/default'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRoute, useRouter } from 'vue-router'
const route = useRoute()
const router = useRouter()

const handleConsentRequest = computed(() => {
  return route.query.isWithdraw ? sendWithdrawConsentRequest : sendConsentRequest
})

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

// Partner Config Data -------------------------------------------------------

import { usePartner } from '@/composables/partner'
const { partnerInfo } = usePartner()

// ---------------------------------------------------------------------------

// Page detail ---------------------------------------------------------------

// Detail on the page
interface IDetail {
  icon: string
  channel: string
  type: InputBoxType
  error: string
  success: string
  change: string
  changeIcon: string
  cant: string
  mask?: string
  placeholder?: string
}

const detail = computed(() => {
  if (route.query.channel === 'mobile') {
    return {
      icon: 'fas fa-comment-sms',
      channel: t('title.mobile'),
      type: 'mask',
      mask: MOBILE_MASK,
      placeholder: MOBILE_PLACEHOLDER,
      error: t('error.cannotSendMobile'),
      success: t('success.sentMobile'),
      change: t('title.consentChangeToEmail'),
      changeIcon: 'fas fa-envelope',
      cant: t('title.consentCantEmail'),
    } as IDetail
  }
  return {
    icon: 'fas fa-envelope',
    channel: t('title.email'),
    type: 'text',
    placeholder: EMAIL_PLACEHOLDER,
    error: t('error.cannotSendEmail'),
    success: t('success.sentEmail'),
    change: t('title.consentChangeToMobile'),
    changeIcon: 'fas fa-comment-sms',
    cant: t('title.consentCantMobile'),
  } as IDetail
})

const otherVia = computed(() => {
  if (route.query.channel === 'mobile') return 'email'
  return 'mobile'
})

// ---------------------------------------------------------------------------

// Cooldown Timer ------------------------------------------------------------

import { useCooldown } from '@/composables/cooldown'

// Cooldown for 'Resend' button
const { counter: resendCounter, startCooldown: startResendCooldown } = useCooldown()

// Cooldown for 'Next' button
const { counter: nextCounter, startCooldown: startNextCooldown } = useCooldown(45)

// ---------------------------------------------------------------------------

// Send consent request ------------------------------------------------------

import axios, { AxiosError } from 'axios'
import { ValidationError } from 'joi'
import { validateDestination } from './validators/destination'
import { getCSRFConfig } from '@/utils/auth'

// Send State
const INITIAL_STATE = {
  sent: false,
  invalid: false,
  success: false,
  alternative: false,
  failCount: 0,
  sentCount: 0,
}
const destination = ref('')
const state = reactive({ ...INITIAL_STATE })
const hiddenNextButton = ref(true)

// Button Config
const buttonConfig = computed(() => {
  if (state.sent) return { label: t('common.resend'), icon: 'fa-solid fa-redo' }
  return { label: t('common.send'), icon: 'fa-solid fa-paper-plane' }
})

// Change channel to request consent
function changeChannel() {
  // Reset state
  Object.assign(state, { ...INITIAL_STATE })
  Object.assign(displayMessage, { ...INITIAL_DISPLAY_STATE })
  destination.value = ''
  // Change route
  router.push({ name: 'consentRequest', query: { ...route.query, channel: otherVia.value } })
}

// Validation Display
watch(destination, () => (state.invalid = false))

// Send consent request
async function sendConsentRequest() {
  try {
    const customerId = parseInt(route.query.cid as string)

    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // Validation
    const validation = validateDestination(
      destination.value,
      route.query.channel as ConsentChannel,
      customerId
    )
    if (validation.error) throw validation.error

    // Start cooldown for 'Resend' button
    startResendCooldown()

    // Send Request
    state.sent = true
    const body = { destination: destination.value, channel: route.query.channel, cid: customerId }
    const result = await axios.post('/api/consent/request', body, getCSRFConfig())

    // Update states
    state.sentCount++
    displayMessage.value.severity = 'success'
    displayMessage.value.message = detail.value.success
    state.success = true

    // Open consent page if exists
    if (result.data.url) window.open(`/consent/give/${result.data.url}`, '_blank')

    // Create pipe to receive consent response
    const token = result.data.token
    createWSConnection(token)
    hiddenNextButton.value = false

    // Start cooldown for 'Next' button
    startNextCooldown()
  } catch (error) {
    displayMessage.value.severity = 'error'
    // Handle Error by type
    if (error instanceof ValidationError) {
      state.invalid = true
      displayMessage.value.message = t(error.message)
    } else if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      state.failCount++
      displayMessage.value.message = e.message
    } else {
      state.failCount++
      console.error(error)
      displayMessage.value.message = detail.value.error
    }
  } finally {
    displayMessage.value.isShown = true
    setLoading(false)
  }
}

// ---------------------------------------------------------------------------

// Confirm consented ---------------------------------------------------------

const confirmConsentedDialog = ref()

function openConfirmConsentedDialog() {
  if (nextCounter.value) return
  confirmConsentedDialog.value.visible = true
}

function confirmConsented() {
  router.push({ name: 'registerKit', query: { cid: route.query.cid, consented: 1 } })
}

// ---------------------------------------------------------------------------

// Send withdraw consent
async function sendWithdrawConsentRequest() {
  try {
    const customerId = parseInt(route.query.cid as string)

    // Validation
    const validation = validateDestination(
      destination.value,
      route.query.channel as ConsentChannel,
      customerId
    )
    if (validation.error) throw validation.error

    // Start cooldown for 'Resend' button
    // startResendCooldown()

    // Send Request
    state.sent = true
    const body = { destination: destination.value, channel: route.query.channel, cid: customerId }
    const result = await axios.post('/api/consent/withdraw', body, getCSRFConfig())

    // Update states
    state.sentCount++
    displayMessage.value.severity = 'success'
    displayMessage.value.message = detail.value.success
    state.success = true

    // Open consent page if exists
    if (result.data.url) window.open(`/consent/withdraw/${result.data.url}`, '_blank')

    // Create pipe to receive consent response
    const token = result.data.token
    createWSConnection(token)
    hiddenNextButton.value = false

    // Start cooldown for 'Next' button
    // startNextCooldown()
  } catch (error) {
    displayMessage.value.severity = 'error'
    // Handle Error by type
    if (error instanceof ValidationError) {
      state.invalid = true
      displayMessage.value.message = t(error.message)
    } else if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      state.failCount++
      displayMessage.value.message = e.message
    } else {
      state.failCount++
      console.error(error)
      displayMessage.value.message = detail.value.error
    }
  } finally {
    displayMessage.value.isShown = true
  }
}

// ---------------------------------------------------------------------------

// Web Socket ----------------------------------------------------------------

// Create websocket connection to receive consent response
function createWSConnection(token: string) {
  const websocket = new WebSocket(location.protocol == 'https:' ? `wss://${partnerInfo.value.domain_slug}.modgut.com/ws` : `ws://${partnerInfo.value.ext_ip}:8100/ws`)
  websocket.onopen = () => websocket.send(token)
  websocket.onmessage = handleWSMessage
}

// Handle incoming consent status from websockets
const receivedNotify = ref(false)
function handleWSMessage() {
  receivedNotify.value = true
}

// ---------------------------------------------------------------------------
</script>
