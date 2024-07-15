<template>
  <Accordion :activeIndex="0" expandIcon="pi pi-chevron-up">
    <AccordionTab v-if="displayInfo.consent">
      <template #header>
        <div class="tw-w-full tw-flex tw-justify-between">
          <div class="tw-flex tw-items-center">
            <div class="tw-w-12 sm:tw-w-10 tw-text-center">
              <p class="fa-solid fa-signature"></p>
            </div>
            <p v-if="consentInfo.consent_type === 'minor'">
              {{ t('title.consentForMinor') }}
            </p>
            <p v-if="consentInfo.consent_type === 'adult'">
              {{ t('title.consentForAdult') }}
            </p>
          </div>
          <Button
            :label="t('title.download')"
            icon="fa-solid fa-download"
            size="large"
            class="c-btn-pri tw-mr-5 tw-hidden sm:tw-block"
            @click="downloadPDF($event, consentInfo.file_path)"
          />
        </div>
      </template>
      <div v-if="consentInfo.file_path">
        <iframe
          id="consent"
          :src="getConsentFileUrl(consentInfo.file_path)"
          class="tw-w-full tw-aspect-a4 lg:tw-aspect-video tw-hidden md:tw-block"
        ></iframe>
        <div class="tw-relative sm:tw-block md:tw-hidden">
          <div
            class="tw-w-full tw-aspect-a4 lg:tw-aspect-video tw-bg-black tw-absolute tw-bg-opacity-50 tw-flex tw-items-center tw-justify-center"
          >
            <Button
              :label="t('title.download')"
              icon="fa-solid fa-download"
              size="large"
              class="c-btn-pri"
              @click="downloadPDF($event, consentInfo.file_path)"
            />
          </div>
          <object
            :data="getConsentFileUrl(consentInfo.file_path)"
            type="application/pdf"
            width="100%"
            class="tw-aspect-a4"
          ></object>
        </div>
      </div>
      <LoadingScreen v-else />
      <div class="tw-mt-6">
        <div class="tw-grid sm:tw-grid-cols-2 tw-gap-6">
          <InputBox
            id="consent-number-given"
            :modelValue="consentInfo.amount"
            :label="t('title.consentNumberGiven')"
            disabled
            readOnly
          />
          <InputBox
            id="consent-method"
            :modelValue="consentInfo.consent_method"
            :label="t('title.consentMethod')"
            type="dropdown"
            :options="CONSENT_METHOD_CHOICES"
            disabled
            readOnly
          />
          <InputBox
            id="consent-date"
            :modelValue="convertDate(consentInfo.consent_date)"
            :label="t('date.consent')"
            disabled
            readOnly
          />
          <InputBox
            id="consent-advisor"
            :modelValue="consentInfo.consent_requester"
            :label="t('title.consentRequester')"
            disabled
            readOnly
          />
        </div>
        <div class="tw-text-right tw-mt-5">
          <Button
            v-if="route.name == 'customerInfo'"
            @click="
              router.push({
                name: 'consentTypes',
                query: { isWithdraw: 'true', cid: route.params.id },
              })
            "
            :label="t('action.consentWithdraw')"
            icon="fa-solid fa-times"
            size="large"
            class="c-btn-tri-light tw-pl-[0.6rem]"
            :disabled="!!isDifferentAffiliate"
            v-tooltip.top="
              isDifferentAffiliate ? t('instruction.noRightToRequestWithdrawConsent') : undefined
            "
          />
        </div>
      </div>
    </AccordionTab>
    <AccordionTab v-if="displayInfo.regPartner">
      <template #header>
        <div class="tw-w-full tw-flex tw-justify-between">
          <div class="tw-flex tw-items-center">
            <div class="tw-w-12 sm:tw-w-10 tw-text-center">
              <p v-if="regPartnerInfo.permission_type === 'minor'" class="fa-solid fa-children"></p>
              <p v-if="regPartnerInfo.permission_type === 'adult'" class="fa-solid fa-user"></p>
            </div>
            <p v-if="regPartnerInfo.permission_type === 'minor'">
              {{ t('title.requestToRegisterMinor') }}
            </p>
            <p v-if="regPartnerInfo.permission_type === 'adult'">
              {{ t('title.requestToRegisterAdult') }}
            </p>
          </div>
          <Button
            :label="t('title.download')"
            icon="fa-solid fa-download"
            size="large"
            class="c-btn-pri tw-mr-5 tw-hidden sm:tw-block"
            @click="downloadPDF($event, regPartnerInfo.file_path)"
          />
        </div>
      </template>
      <div v-if="regPartnerInfo.file_path">
        <iframe
          id="reg_partner"
          :src="getConsentFileUrl(regPartnerInfo.file_path)"
          class="tw-w-full tw-aspect-a4 lg:tw-aspect-video tw-hidden md:tw-block"
        ></iframe>
        <div class="tw-relative sm:tw-block md:tw-hidden">
          <div
            class="tw-w-full tw-aspect-a4 lg:tw-aspect-video tw-bg-black tw-absolute tw-bg-opacity-50 tw-flex tw-items-center tw-justify-center"
          >
            <Button
              :label="t('title.download')"
              icon="fa-solid fa-download"
              size="large"
              class="c-btn-pri"
              @click="downloadPDF($event, regPartnerInfo.file_path)"
            />
          </div>
          <object
            :data="getConsentFileUrl(regPartnerInfo.file_path)"
            type="application/pdf"
            width="100%"
            class="tw-aspect-a4"
          ></object>
        </div>
      </div>
      <LoadingScreen v-else />
      <div class="tw-mt-6">
        <div class="tw-grid sm:tw-grid-cols-2 tw-gap-6">
          <InputBox
            id="consent-number-given"
            :modelValue="regPartnerInfo.amount"
            :label="t('title.consentNumberGiven')"
            disabled
            readOnly
          />
          <InputBox
            id="consent-method"
            :modelValue="regPartnerInfo.permission_method"
            :label="t('title.consentMethod')"
            type="dropdown"
            :options="CONSENT_METHOD_CHOICES"
            disabled
            readOnly
          />
          <InputBox
            id="consent-date"
            :modelValue="convertDate(regPartnerInfo.permission_date)"
            :label="t('date.consent')"
            disabled
            readOnly
          />
          <InputBox
            id="consent-advisor"
            :modelValue="regPartnerInfo.permission_requester"
            :label="t('title.consentRequester')"
            disabled
            readOnly
          />
        </div>
      </div>
    </AccordionTab>
    <AccordionTab v-if="displayInfo.parentRegPartner && parentRegPartnerInfo">
      <template #header
        ><div class="tw-w-full tw-flex tw-justify-between">
          <div class="tw-flex tw-items-center">
            <div class="tw-w-12 sm:tw-w-10 tw-text-center">
              <p class="fa-solid fa-user"></p>
            </div>
            <p>
              {{ t('title.requestToRegisterAdult') }}
            </p>
          </div>
          <Button
            :label="t('title.download')"
            icon="fa-solid fa-download"
            size="large"
            class="c-btn-pri tw-mr-5 tw-hidden sm:tw-block"
            @click="downloadPDF($event, parentRegPartnerInfo.file_path)"
          />
        </div>
      </template>
      <div v-if="parentRegPartnerInfo.file_path">
        <iframe
          id="consent"
          :src="getConsentFileUrl(parentRegPartnerInfo.file_path)"
          class="tw-w-full tw-aspect-a4 lg:tw-aspect-video tw-hidden md:tw-block"
        ></iframe>
        <div class="tw-relative sm:tw-block md:tw-hidden">
          <div
            class="tw-w-full tw-aspect-a4 lg:tw-aspect-video tw-bg-black tw-absolute tw-bg-opacity-50 tw-flex tw-items-center tw-justify-center"
          >
            <Button
              :label="t('title.download')"
              icon="fa-solid fa-download"
              size="large"
              class="c-btn-pri"
              @click="downloadPDF($event, parentRegPartnerInfo.file_path)"
            />
          </div>
          <object
            :data="getConsentFileUrl(parentRegPartnerInfo.file_path)"
            type="application/pdf"
            width="100%"
            class="tw-aspect-a4"
          ></object>
        </div>
      </div>
      <LoadingScreen v-else />
      <div class="tw-mt-6">
        <div class="tw-grid sm:tw-grid-cols-2 tw-gap-6">
          <InputBox
            id="consent-number-given"
            :modelValue="regPartnerInfo.amount"
            :label="t('title.consentNumberGiven')"
            disabled
            readOnly
          />
          <InputBox
            id="consent-method"
            :modelValue="regPartnerInfo.permission_method"
            :label="t('title.consentMethod')"
            type="dropdown"
            :options="CONSENT_METHOD_CHOICES"
            disabled
            readOnly
          />
          <InputBox
            id="consent-date"
            :modelValue="convertDate(regPartnerInfo.permission_date)"
            :label="t('date.consent')"
            disabled
            readOnly
          />
          <InputBox
            id="consent-advisor"
            :modelValue="regPartnerInfo.permission_requester"
            :label="t('title.consentRequester')"
            disabled
            readOnly
          />
        </div>
      </div>
    </AccordionTab>
  </Accordion>
</template>

<script lang="ts" setup>
import { onMounted, reactive, watch } from 'vue'

import dayjs from 'dayjs'

import Accordion from 'primevue/accordion'
import AccordionTab from 'primevue/accordiontab'
import LoadingScreen from '@/components/built-in/LoadingScreen.vue'
import InputBox from '@/components/InputBox.vue'

import { IConsentInfo, IRegPartnerInfo } from '@/types/data'
import { CONSENT_METHOD_CHOICES } from '@/defaults'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRoute, useRouter } from 'vue-router'
const route = useRoute()
const router = useRouter()

const props = defineProps<{
  consentInfo: IConsentInfo
  regPartnerInfo: IRegPartnerInfo
  parentRegPartnerInfo?: IRegPartnerInfo
  isDifferentAffiliate?: Boolean
}>()

function getConsentFileUrl(file_path: string) {
  return `${window.location.origin}/api/consent/files/${file_path}`
}

function convertDate(date: string) {
  return dayjs(date).format('DD/MM/YYYY')
}

function downloadPDF(event: any, file_path: string) {
  // Prevent expand accordion on click print button
  event.stopPropagation()
  window.open(getConsentFileUrl(file_path), '_blank')
}

const displayInfo = reactive({
  consent: false,
  regPartner: false,
  parentRegPartner: false,
})

async function initDisplay() {
  const isCustomerInfoRoute = route.name === 'customerInfo'
  const queryParams = route.query
  const hasNoQueryParams =
    !queryParams.displayConsentInfo &&
    !queryParams.displayRegPartnerInfo &&
    !queryParams.displayParentRegPartnerInfo

  if (isCustomerInfoRoute || hasNoQueryParams) {
    setDisplayFromProps()
  } else {
    setDisplayFromQueryAndProps()
  }
}

function setDisplayFromProps() {
  displayInfo.consent = !!props.consentInfo.file_path
  displayInfo.regPartner = !!props.regPartnerInfo.file_path
  displayInfo.parentRegPartner = !!props.parentRegPartnerInfo?.file_path
}

function setDisplayFromQueryAndProps() {
  const query = route.query
  displayInfo.consent = query.displayConsentInfo === 'true' && !!props.consentInfo.file_path
  displayInfo.regPartner =
    query.displayRegPartnerInfo === 'true' && !!props.regPartnerInfo.file_path
  displayInfo.parentRegPartner =
    query.displayParentRegPartnerInfo === 'true' && !!props.parentRegPartnerInfo?.file_path
}

watch(
  () => [props.consentInfo, props.regPartnerInfo, props.parentRegPartnerInfo],
  () => {
    initDisplay()
  },
  { immediate: true, deep: true }
)

onMounted(() => {
  initDisplay()
})
</script>
