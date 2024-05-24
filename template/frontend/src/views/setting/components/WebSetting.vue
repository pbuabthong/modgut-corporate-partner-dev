<template>
  <PartnerInfo :partnerInfo="partnerInfo" :logoFile="logoFile" />
  <Container :title="''">
    <Container v-for="configGroup in config" :title="t(configGroup.title)" bordered>
      <ul class="tw-ml-3 sm:tw-ml-6">
        <div
          v-for="(question, qKey, qindex) in configGroup.questions"
          :class="{
            'tw-mt-12': qindex,
          }"
          class="xl:tw-ml-6"
        >
          <li class="tw-mb-3">
            <label>{{ question.index }} {{ t(question.label) }}</label>
            <div v-if="question.subLabel" class="tw-text-slate-500">{{ t(question.subLabel) }}</div>
          </li>
          <div
            v-for="choice of question.choices"
            class="tw-items-center tw-ml-6 tw-mr-10 tw-gap-4 tw-flex tw-mb-2"
          >
            <RadioButton
              v-if="qKey === 'C1_1_is_lifestyle_questionnaire_mandatory' && disabledC2"
              :name="choice.label"
              :value="choice.value"
              disabled
            />
            <RadioButton
              v-else
              v-model="partnerInfo[qKey as keyof IPartner]"
              :name="choice.label"
              :value="choice.value"
              disabled
            />
            <div>
              <label :for="choice.label" class="tw-mb-0">{{ t(choice.label) }}</label>
              <div
                v-if="checkDisplayAffiliatesButton(qKey as string, choice.value)"
                class="tw-mt-1"
              >
                <Button
                  @click="router.push({ name: 'affiliates' })"
                  :label="t('action.viewAffiliates')"
                  icon="fa-solid fa-chevron-right"
                  class="c-btn-pri tw-p-1"
                ></Button>
              </div>
              <div
                v-if="
                  qKey === 'B2_noti_recipient_org' &&
                  choice.value === 'affiliate' &&
                  partnerInfo.B2_noti_recipient_org === 'affiliate'
                "
                class="tw-flex tw-items-center tw-gap-2 tw-mt-2"
              >
                <Checkbox
                  inputId="B2_2_noti_from_modgut_to_partner_doctor"
                  v-model="partnerInfo.B2_2_noti_from_modgut_to_partner_doctor"
                  binary
                  disabled
                />
                <label for="B2_2_noti_from_modgut_to_partner_doctor" class="tw-text-xs tw-mb-0">
                  {{ t('webSetting.bQ2_2') }}
                </label>
              </div>
            </div>
          </div>
          <ul v-if="question.subQuestions">
            <div
              v-for="(subQuestion, sqKey) in question.subQuestions"
              :class="{
                'tw-mt-6': sqKey,
                'tw-cursor-not-allowed tw-bg-slate-100 tw-opacity-30':
                  sqKey === 'C1_1_is_lifestyle_questionnaire_mandatory' && disabledC2,
              }"
              class="tw-ml-6"
            >
              <li class="tw-mb-2">
                <label>{{ subQuestion.index }} {{ t(subQuestion.label) }}</label>
              </li>
              <div
                v-for="choice of (subQuestion.choices as IChoice[])"
                class="tw-flex tw-items-center tw-gap-4 sm:tw-ml-6 tw-mb-2"
              >
                <RadioButton
                  v-model="partnerInfo[sqKey as keyof IPartner]"
                  :name="formatLocaleLabel(choice.label)"
                  :value="choice.value"
                  disabled
                />
                <label :for="formatLocaleLabel(choice.label)" class="tw-mb-0 tw-flex tw-flex-row">
                  {{ formatLocaleLabel(choice.label) }}
                </label>
              </div>

              <ul v-if="question.subQuestions[sqKey].subQuestions">
                <div
                  v-for="(subQuestion2, sqKey2) in question.subQuestions[sqKey].subQuestions"
                  :class="{
                    'tw-mt-6': sqKey2,
                    'tw-cursor-not-allowed tw-bg-slate-100 tw-opacity-30':
                      sqKey2 === 'A1_1_1_day2delay_send_report' && disabledA1_1_1,
                  }"
                  class="tw-ml-6"
                >
                  <li class="tw-mb-2">
                    <label>{{ subQuestion2.index }} {{ t(subQuestion2.label) }}</label>
                  </li>
                  <div
                    v-for="(mailChoice, mkey) of subQuestion2.keyedChoices"
                    class="tw-flex tw-items-center tw-gap-4 sm:tw-ml-6 tw-mb-2"
                  >
                    <RadioButton
                      v-model="partnerInfo[sqKey2 as keyof IPartner]"
                      :name="mailChoice.label"
                      :value="checkReportDelayDay(mkey as string, sqKey2 as keyof IPartner)"
                      disabled
                    />
                    <div>
                      <label
                        :for="mailChoice.label"
                        class="tw-mb-0 tw-flex tw-flex-row"
                        :class="{
                          'mt-4': mailChoice.label === 'action.sendReportLater',
                        }"
                      >
                        {{ t(mailChoice.label) }}
                      </label>
                      <InputBox
                        v-if="mailChoice.label === 'action.sendReportLater'"
                        :id="`${qKey}-${mkey}`"
                        v-model="partnerInfo.A1_1_1_day2delay_send_report"
                        type="number"
                        :allowEmpty="false"
                        readOnly
                        disabled
                        class="tw-w-full tw-max-w-[24rem] sm:tw-min-w-[24rem]"
                        :suffixAddon="t('common.day')"
                      />
                    </div>
                  </div>
                </div>
              </ul>
            </div>
          </ul>
          <div
            v-if="question.keyedChoices && checkEmailChoiceDisplay(qKey as string)"
            class="tw-mt-6 tw-ml-16"
          >
            <div class="tw-flex tw-flex-wrap tw-gap-6">
              <div
                v-for="(mailChoice, mkey) of question.keyedChoices"
                class="tw-flex tw-items-center tw-gap-4"
              >
                <RadioButton
                  v-model="partnerInfo[question.answerKey as keyof IPartner]"
                  :name="mailChoice.label"
                  :value="checkMatchPartnerEmail(mkey as string, question.answerKey as keyof IPartner)"
                  disabled
                />
                <div>
                  <label :for="mailChoice.label" class="tw-mb-0 tw-flex tw-flex-row">
                    {{ t(mailChoice.label) }}
                  </label>
                  <InputBox
                    :id="`${qKey}-${mkey}`"
                    v-model="partnerInfo[mailInputBoxDisplay[mkey as keyof typeof mail] as keyof IPartner]"
                    readOnly
                    disabled
                    class="tw-w-full tw-max-w-[24rem] sm:tw-min-w-[24rem]"
                  />
                </div>
              </div>
            </div>
          </div>
        </div>
      </ul>
    </Container>
  </Container>
</template>
<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'

import RadioButton from 'primevue/radiobutton'
import Checkbox from 'primevue/checkbox'
import Container from '@/components/Container.vue'
import PartnerInfo from './PartnerInfo.vue'
import Button from '@/components/Button.vue'
import InputBox from '@/components/InputBox.vue'

import { IChoice } from '@/types'
import { IPartner } from '@/types/data'
import { SINGLE_PARTNER_TYPES } from '@/defaults/partner'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useLocaleFormatter } from '@/composables/localeFormatter'
const { formatLocaleLabel } = useLocaleFormatter()

import { useRouter } from 'vue-router'
const router = useRouter()

import { webConfigFormConfig as config } from '../configs/webConfig.ts'

// Partner Config Data -----------------------------------

import { usePartner } from '@/composables/partner'
const { partnerInfo } = usePartner()

// -------------------------------------------------------

// Logo --------------------------------------------------

const logoFile = ref<File>()

onMounted(async () => {
  const logo = await fetch('/images/logo-partner.webp')
  logoFile.value = new File([await logo.blob()], 'logo-partner.webp')
})

// -------------------------------------------------------

// Mail --------------------------------------------------

// List of email
const mail = computed(() => {
  const partnerEmail = partnerInfo.value.primary_email
  const otherEmail_B2_1 = partnerInfo.value.B2_1_noti_from_modgut_to_partner_email
  const otherEmail_B4_2 = partnerInfo.value.B4_2_noti_from_affiliate_to_partner_email
  return { partnerEmail, otherEmail_B2_1, otherEmail_B4_2 }
})

// Displaying email in input box under radio button
const mailInputBoxDisplay = computed(() => {
  const partnerEmail = 'primary_email'
  const otherEmail_B2_1 = 'B2_1_noti_from_modgut_to_partner_email'
  const otherEmail_B4_2 = 'B4_2_noti_from_affiliate_to_partner_email'
  return { partnerEmail, otherEmail_B2_1, otherEmail_B4_2 }
})

// -------------------------------------------------------

// Boolean from computed for apply disabled class when the condition is met
const disabledA1_1_1 = computed(() => {
  return partnerInfo.value.A1_1_is_order_noti_from_modgut_to_partner_customer_allowed === false
})

const disabledC2 = computed(() => {
  return partnerInfo.value.C1_is_lifestyle_questionnaire_required === false
})

// -------------------------------------------------------

// Check if mail is same as partner email
function checkMatchPartnerEmail(key: string | null, answerKey: keyof IPartner) {
  // Function checkMatchPartnerEmail is used to check if the email is the same as the partner email
  // when radio button is toggled from partner email to other email the return value will be in the input box
  return key == 'partnerEmail'
    ? ' '
    : partnerInfo.value[answerKey] === ' '
    ? ''
    : partnerInfo.value[answerKey]
}

function checkReportDelayDay(key: string | null, answerKey: keyof IPartner) {
  // Function checkReportDelayDay is used to check the value of the radio button when the radio button is toggled
  // sendReportImmediately will return 0, sendReportLater will return the value of the radio button (default 1)
  return key == 'sendReportImmediately'
    ? 0
    : partnerInfo.value[answerKey] === 0
    ? 1
    : partnerInfo.value[answerKey]
}

// Check if email choice should be displayed
function checkEmailChoiceDisplay(key: string) {
  switch (key) {
    case 'B2_noti_recipient_org':
      return partnerInfo.value.B2_noti_recipient_org === 'main_partner'
    default:
      return partnerInfo.value[key as keyof IPartner]
  }
}

// Check if display affiliates button should be displayed
function checkDisplayAffiliatesButton(key: string, choiceValue: any) {
  // Always disable the button for single partner types
  if (SINGLE_PARTNER_TYPES.includes(partnerInfo.value.type)) return false

  // Check if the button should be displayed
  switch (key) {
    case 'B2_noti_recipient_org':
      return choiceValue === 'affiliate' && partnerInfo.value.B2_noti_recipient_org === 'affiliate'
    case 'B3_1_noti_from_partner_to_affiliate_required':
      return true
    default:
      return false
  }
}
</script>
