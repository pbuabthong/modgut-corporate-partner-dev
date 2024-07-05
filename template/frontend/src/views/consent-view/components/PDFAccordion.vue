<template>
    <Accordion :activeIndex="0" expandIcon="pi pi-chevron-up">
      <AccordionTab>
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
              class="c-btn-pri tw-mr-2 tw-hidden sm:tw-block"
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
            <object :data="consentInfo.file_path" type="application/pdf" width="100%"></object>
          </div>
        </div>
        <LoadingScreen v-else />
        <div class="tw-mt-6">
          <div class="tw-grid sm:tw-grid-cols-2 tw-gap-6">
            <InputBox
              id="consent-number-given"
              :modelValue="consentInfo.amount"
              :label="t('title.consentNumberGiven')"
              :disabled="true"
              readOnly
            />
            <InputBox
              id="consent-method"
              :modelValue="consentInfo.consent_method"
              :label="t('title.consentMethod')"
              :disabled="true"
              readOnly
            />
            <InputBox
              id="consent-date"
              :modelValue="convertDate(consentInfo.consent_date)"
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
      <AccordionTab v-if="regPartnerInfo?.file_path">
        <template #header>
          <div class="tw-w-full tw-flex tw-justify-between">
            <div class="tw-flex tw-items-center">
              <div class="tw-w-12 sm:tw-w-10 tw-text-center">
                <p
                  v-if="regPartnerInfo.permission_type === 'minor'"
                  class="fa-solid fa-children"
                ></p>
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
              class="c-btn-pri tw-mr-2 tw-hidden sm:tw-block"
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
            <object :data="regPartnerInfo.file_path" type="application/pdf" width="100%"></object>
          </div>
        </div>
        <LoadingScreen v-else />
        <div class="tw-mt-6">
          <div class="tw-grid sm:tw-grid-cols-2 tw-gap-6">
            <InputBox
              id="consent-number-given"
              :modelValue="regPartnerInfo.amount"
              :label="t('title.consentNumberGiven')"
              :disabled="true"
              readOnly
            />
            <InputBox
              id="consent-method"
              :modelValue="regPartnerInfo.permission_method"
              :label="t('title.consentMethod')"
              :disabled="true"
              readOnly
            />
            <InputBox
              id="consent-date"
              :modelValue="convertDate(regPartnerInfo.permission_date)"
              :label="t('date.consent')"
              :disabled="true"
              readOnly
            />
            <InputBox
              id="consent-advisor"
              :modelValue="regPartnerInfo.permission_requester"
              :label="t('title.consentRequester')"
              :disabled="true"
              readOnly
            />
          </div>
        </div>
      </AccordionTab>
      <AccordionTab v-if="parentRegPartnerInfo?.file_path">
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
              class="c-btn-pri tw-mr-2 tw-hidden sm:tw-block"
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
              :data="parentRegPartnerInfo.file_path"
              type="application/pdf"
              width="100%"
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
              :disabled="true"
              readOnly
            />
            <InputBox
              id="consent-method"
              :modelValue="regPartnerInfo.permission_method"
              :label="t('title.consentMethod')"
              :disabled="true"
              readOnly
            />
            <InputBox
              id="consent-date"
              :modelValue="convertDate(regPartnerInfo.permission_date)"
              :label="t('date.consent')"
              :disabled="true"
              readOnly
            />
            <InputBox
              id="consent-advisor"
              :modelValue="regPartnerInfo.permission_requester"
              :label="t('title.consentRequester')"
              :disabled="true"
              readOnly
            />
          </div>
        </div>
      </AccordionTab>
    </Accordion>
</template>

<script lang="ts" setup>
import dayjs from 'dayjs'

import Accordion from 'primevue/accordion'
import AccordionTab from 'primevue/accordiontab'
import LoadingScreen from '@/components/built-in/LoadingScreen.vue'
import InputBox from '@/components/InputBox.vue'

import { IConsentInfo, IRegPartnerInfo } from '@/types/data'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRoute, useRouter } from 'vue-router'
const route = useRoute()
const router = useRouter()

defineProps<{
  consentInfo: IConsentInfo
  regPartnerInfo: IRegPartnerInfo
  parentRegPartnerInfo?: IRegPartnerInfo
  isDifferentAffiliate?: Boolean,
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

</script>
