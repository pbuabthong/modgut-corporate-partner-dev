<template>
  <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
    {{ displayMessage.message }}
  </Message>
  <Message
    v-else-if="success && route.name === 'consentPreview'"
    severity="success"
    :closable="false"
  >
    {{ t('success.givenConsent') }}
  </Message>
  <div
    v-if="route.name === 'consentPrint'"
    class="tw-flex tw-justify-between tw-items-center tw-mb-6"
  >
    <Header :title="t('common.print')" icon="fa-solid fa-print" class="tw-w-fit">
      <template #subtitle>
        <p>{{ t('instruction.haveToPrintComplete') }}</p>
      </template>
    </Header>
  </div>
  <!-- withdrawn success case -->
  <Message v-if="isWithdraw && success" severity="success" :closable="false">{{
    t('success.withdrawenConsent')
  }}</Message>
  <!-- already active consent and already withdrawn consent case -->
  <div
    v-else-if="
      templateFileAccordions.length == 0 && permissionStatus && route.name === 'consentPrint'
    "
  >
    <Message v-if="isWithdraw" severity="warn" :closable="false">
      {{ t('error.noActiveConsent') }}</Message
    >
    <Message v-else severity="warn" :closable="false">
      {{ t('error.alreadyHasActiveConsent') }}</Message
    >
  </div>
    <!-- different affiliate case -->
    <div v-else-if="isDifferentAffiliate && permissionStatus">
    <Message v-if="isWithdraw" severity="error" :closable="false">
      {{ t('instruction.noRightToRequestWithdrawConsent') }}</Message
    >
    <Message v-else severity="error" :closable="false">
      {{ t('instruction.noRightToRequestConsent') }}</Message
    >
  </div>
  <Accordion
    v-else-if="route.name === 'consentPrint' && !success"
    :activeIndex="templateFileAccordions.length == 1 ? 0 : undefined"
    expandIcon="pi pi-chevron-up"
  >
    <AccordionTab v-for="(templateFileAccordion, index) in templateFileAccordions" :key="index">
      <template #header>
        <div class="tw-w-full tw-flex tw-justify-between">
          <div class="tw-flex tw-items-center">
            <div class="tw-w-10 tw-text-center">
              <p :class="templateFileAccordion.accordion.icon"></p>
            </div>
            <p>{{ templateFileAccordion.accordion.label }}</p>
            <div v-if="templateFileAccordion.accordion.printed">
              <span class="fa-solid fa-circle-check tw-text-lg tw-text-emerald-500 tw-w-10"></span>
            </div>
            <div v-else>
              <span
                class="fa-solid fa-circle-exclamation tw-text-lg tw-text-yellow-500 tw-w-10"
              ></span>
            </div>
          </div>
          <Button
            :label="t('common.print')"
            icon="fa-solid fa-print"
            size="large"
            class="c-btn-pri tw-mr-2"
            @click="print($event, index, templateFileAccordion.templatePath)"
          />
        </div>
      </template>
      <iframe
        id="consent"
        :src="templateFileAccordion.templatePath + '#toolbar=0'"
        class="tw-w-full tw-aspect-a4 lg:tw-aspect-video tw-hidden md:tw-block"
      ></iframe>
    </AccordionTab>
  </Accordion>
  <PDFAccordion
    v-else
    :consentInfo="consentInfo"
    :regPartnerInfo="regPartnerInfo"
    :parentRegPartnerInfo="parentRegPartnerInfo"
  />
  <div class="tw-flex tw-justify-between tw-items-center tw-mt-6">
    <Button
      @click="handleBack"
      buttonType="leftSlash"
      :label="t('common.previous')"
      icon="fa-solid fa-caret-left"
      rounded
      class="c-btn-slate"
    />
    <Button
      v-if="!isWithdraw || (isWithdraw && !success)"
      @click="handleNext"
      buttonType="rightSlash"
      :label="t('common.next')"
      icon="fa-solid fa-caret-right"
      rounded
      :isLoading="isLoading"
      :disabled="
        isLoading ||
        (disableGoingNext && route.name === 'consentPrint') ||
        (templateFileAccordions.length == 0 && route.name === 'consentPrint')
      "
      class="c-btn-pri"
    />
  </div>
  <Dialog
    v-model:visible="confirming"
    type="warn"
    noLabel="common.cancel"
    yesLabel="common.save"
    :disabled="isLoading || !confirmSent"
    @confirm="handleConsentRequest"
  >
    <div class="tw-text-center">
      <div class="tw-mb-6">
        <span v-if="!isWithdraw">{{ t('instruction.confirmConsent[0]') }}</span>
        <span v-else>{{ t('instruction.confirmWithdrawConsent[0]') }}</span>
        <span class="tw-font-medium">{{ getFullname(accountAuthStore) }}</span
        ><br />
        <span v-if="!isWithdraw">{{ t('instruction.confirmConsent[1]') }}</span>
        <span v-else>{{ t('instruction.confirmWithdrawConsent[1]') }}</span>
        <div class="tw-font-medium tw-text-lg tw-my-3">
          <p v-if="storedCustomer.parent_id && storedCustomer.parent_profile">
            {{ getFullname(storedCustomer.parent_profile) }}
          </p>
          <p v-else>{{ getFullname(storedCustomer) }}</p>
        </div>
        <span v-if="!isWithdraw">{{ t('instruction.confirmConsent[2]') }}</span>
        <span v-else>{{ t('instruction.confirmWithdrawConsent[2]') }}</span>
      </div>
      <div class="tw-text-slate-500">
        <span v-if="!isWithdraw">{{ t('instruction.confirmConsent[3]') }}</span>
        <span v-else>{{ t('instruction.confirmWithdrawConsent[3]') }}</span>
      </div>
      <div class="tw-mt-6">
        <Checkbox inputId="confirm-sent" v-model="confirmSent" :binary="true" class="tw-mr-2" />
        <label for="confirm-sent" class="tw-mb-0">{{ t('common.confirm') }}</label>
      </div>
    </div>
  </Dialog>
  <Dialog v-if="isWithdraw" v-model:visible="successWithdrawDialog" type="success"
    ><p class="tw-text-center">{{ withdrawResponseMessage }}</p>
    <template #action>
      <div class="tw-flex tw-items-center tw-justify-center tw-gap-2 tw-mt-6">
        <Button
          @click="toggleSuccessWithdrawDialog()"
          :label="t('common.close')"
          icon="fa-solid fa-xmark"
          rounded
          buttonType="leftSlash"
          class="c-btn-slate"
        />
      </div>
    </template>
  </Dialog>
</template>

<script lang="ts" setup>
import { ref, computed, watch } from 'vue'
import axios, { AxiosError } from 'axios'

import Header from '@/components/Header.vue'
import Accordion from 'primevue/accordion'
import AccordionTab from 'primevue/accordiontab'
import Message from 'primevue/message'
import Checkbox from 'primevue/checkbox'
import Dialog from '@/components/Dialog.vue'
import Button from '@/components/Button.vue'
import PDFAccordion from '../consent-view/components/PDFAccordion.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

import { accountAuthStore } from '@/stores/auth'
import { storedCustomer } from '@/stores/kitRegistration'
import { getCSRFConfig } from '@/utils/auth'

import { useName } from '@/composables/name'
const { getFullname } = useName()

import { useCustomer } from '@/composables/customer'
const { getPermissionStatus } = useCustomer()

import { ICustomerPermissionStatus, IRelatedAffiliate } from '@/types/data'

const templateFileAccordions = ref<
  Array<{
    templatePath: string
    accordion: { id: string; label: string; icon: string; printed: boolean }
  }>
>([])

const disableGoingNext = computed(
  () =>
    !templateFileAccordions.value.every(
      (templateFileAccordion) => templateFileAccordion.accordion.printed
    )
)

const permissionStatus = ref<ICustomerPermissionStatus | null>(null)
const isWithdraw = ref(false)
const isDifferentAffiliate = ref(true)

// init template pdf file -------------------------------
async function initTemplateFile() {
  permissionStatus.value = await getPermissionStatus(Number(route.query.cid))
  const {
    __is_minor,
    __is_fully_active,
    is_active,
    is_partner_customer,
    parent_is_partner_customer,
  } = permissionStatus.value
  const accountType = __is_minor ? 'minor' : 'adult'
  const language = storedCustomer.value.pref_lang === 'english' ? 'eng' : 'th'
  isWithdraw.value = route.query.isWithdraw === 'true'

  // clear templateFileAccordions
  templateFileAccordions.value = []

  if (isWithdraw.value && is_active) {
    templateFileAccordions.value = [
      {
        templatePath: `/withdraw_consent/v1/${accountType}_${language}.pdf`,
        accordion: {
          id: accountType === 'minor' ? 'withdrawConsentForMinor' : 'withdrawConsentForAdult',
          label:
            accountType === 'minor'
              ? t('title.withdrawConsentForMinor')
              : t('title.withdrawConsentForAdult'),
          icon: 'fa-solid fa-file-circle-xmark',
          printed: false,
        },
      },
    ]
  } else if (!isWithdraw.value && !__is_fully_active) {
    const minorAccordions = [
      {
        condition: !is_partner_customer,
        templatePath: `/reg_partner/v1/${accountType}_${language}.pdf`,
        accordion: {
          id: 'requestToRegisterMinor',
          label: t('title.requestToRegisterMinor'),
          icon: 'fa-solid fa-children',
          printed: false,
        },
      },
      {
        condition: !parent_is_partner_customer,
        templatePath: `/reg_partner/v1/adult_${language}.pdf`,
        accordion: {
          id: 'requestToRegisterAdult',
          label: t('title.requestToRegisterAdult'),
          icon: 'fa-solid fa-user',
          printed: false,
        },
      },
      {
        condition: !is_active,
        templatePath: `/consent/v2/${accountType}_${language}.pdf`,
        accordion: {
          id: 'consentForMinor',
          label: t('title.consentForMinor'),
          icon: 'fa-solid fa-signature',
          printed: false,
        },
      },
    ]

    const adultAccordions = [
      {
        condition: !is_partner_customer,
        templatePath: `/reg_partner/v1/${accountType}_${language}.pdf`,
        accordion: {
          id: 'requestToRegisterAdult',
          label: t('title.requestToRegisterAdult'),
          icon: 'fa-solid fa-user',
          printed: false,
        },
      },
      {
        condition: !is_active,
        templatePath: `/consent/v2/${accountType}_${language}.pdf`,
        accordion: {
          id: 'consentForAdult',
          label: t('title.consentForAdult'),
          icon: 'fa-solid fa-signature',
          printed: false,
        },
      },
    ]

    const accordions = __is_minor ? minorAccordions : adultAccordions

    accordions.forEach(({ condition, templatePath, accordion }) => {
      if (condition) {
        templateFileAccordions.value.push({ templatePath, accordion })
      }
    })
  }

  // Set is differentAffiliate
  if (storedCustomer.value.affiliates) {
    isDifferentAffiliate.value = !storedCustomer.value.affiliates.some(
      (item: IRelatedAffiliate) => item.affiliate.id === accountAuthStore.affiliate?.id
    )
  } else {
    if (!is_partner_customer) isDifferentAffiliate.value = false
    else isDifferentAffiliate.value = true // or handle the undefined case as needed
  }
}
// ------------------------------------------------------

function handleConsentRequest() {
  if (route.name === 'consentPrint') {
    if (isWithdraw.value) {
      if (permissionStatus.value?.is_active) withdrawConsent()
    } else {
      if (!permissionStatus.value?.__is_fully_active) createConsent()
      else return viewConsent()
    }
  }
}

// create active consent --------------------------------
const success = ref(false)

async function createConsent() {
  try {
    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // Send consent response
    const body = {
      customer_id: route.query.cid,
      consent_method: 'partner_paper',
      consent_destination: null,
      staff_id: accountAuthStore.id,
    }
    await axios.post('/api/consent/response', body, getCSRFConfig())
    success.value = true
    templateFileAccordions.value = []

    // route to Consent Preview
    if (!isWithdraw.value) {
      viewConsent()
      getActiveConsent()
    }
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    }
    displayMessage.value.isShown = true
  } finally {
    setLoading(false)
  }
}

// withdraw consent --------------------------------
const withdrawResponseMessage = ref('')
const successWithdrawDialog = ref(false)

async function withdrawConsent() {
  try {
    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // Send consent response
    const body = {
      cid: route.query.cid,
      staff_id: accountAuthStore.id,
      withdrawal_method: 'partner_paper',
      withdrawal_destination: null,
    }
    const result = await axios.put('/api/consent/withdraw', body, getCSRFConfig())
    let responseMessageI18n = result.data.message_i18n
    success.value = responseMessageI18n == 'success.withdrawenConsent'
    successWithdrawDialog.value = true
    withdrawResponseMessage.value = t(`${responseMessageI18n}`)
    templateFileAccordions.value = []
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    }
    displayMessage.value.isShown = true
  } finally {
    setLoading(false)
  }
}

// Handle going to previous page
async function handleBack() {
  switch (route.name) {
    case 'consentPrint':
      return router.push({ name: 'consentAlternative', query: route.query })
    case 'consentPreview':
      await initTemplateFile()
      return router.push({ name: 'consentPrint', query: route.query })
  }
}

// Handle going to next page
import { storedRegistration } from '@/stores/kitRegistration'
const confirming = ref(false)
const confirmSent = ref(false)

function handleNext() {
  switch (route.name) {
    case 'consentPrint':
      confirming.value = true
      break
    case 'consentPreview':
      // check user already fill kit form
      if (storedRegistration.value.hash_code)
        return router.push({ name: 'registerKitConfirmProfile' })
      else router.push({ name: 'registerKit', query: route.query })
  }
}

function print(event: any, index: number, templatePath: string) {
  // Prevent expand tab on click print button
  event.stopPropagation()

  var iframeElement = document.createElement('iframe')
  iframeElement.style.display = 'none'
  iframeElement.src = templatePath
  iframeElement.onload = function () {
    iframeElement.contentWindow?.focus()
    iframeElement.contentWindow?.print()
  }
  document.body.appendChild(iframeElement)
  templateFileAccordions.value[index].accordion.printed = true
}

// get Active Consent -------------------------------------------

import { useConsent } from '@/composables/consent'
const { getConsentInfo } = useConsent()

import { IConsentInfo, IRegPartnerInfo } from '@/types/data'
import { CONSENT_INFO_INIT_STATE, REG_PARTNER_INFO_INIT_STATE } from '@/defaults'

const consentInfo = ref<IConsentInfo>({ ...CONSENT_INFO_INIT_STATE })
const regPartnerInfo = ref<IRegPartnerInfo>({ ...REG_PARTNER_INFO_INIT_STATE })
const parentRegPartnerInfo = ref<IRegPartnerInfo>({ ...REG_PARTNER_INFO_INIT_STATE })

async function getActiveConsent() {
  try {
    const result = await getConsentInfo(Number(route.query.cid as string))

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
  }
}

watch(
  () => storedCustomer.value.id,
  async () => {
    if (route.name === 'consentPrint') {
      await initTemplateFile()
    } else if (route.name === 'consentPreview') {
      await getActiveConsent()
    }
  },
  { immediate: true }
)

function toggleSuccessWithdrawDialog() {
  successWithdrawDialog.value = !successWithdrawDialog.value
}

function viewConsent() {
  router.push({
    name: 'consentPreview',
    query: {
      displayConsentInfo: permissionStatus.value?.is_active ? undefined : 'true',
      displayRegPartnerInfo: permissionStatus.value?.is_partner_customer ? undefined : 'true',
      displayParentRegPartnerInfo: permissionStatus.value?.parent_is_partner_customer
        ? undefined
        : 'true',
      ...route.query,
    },
  })
}
</script>
