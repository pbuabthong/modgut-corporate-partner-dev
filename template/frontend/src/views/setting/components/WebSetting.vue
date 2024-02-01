<template>
  <PartnerInfo :partnerInfo="partnerInfo" :logoFile="logoFile" />
  <Container v-for="configGroup in config" :title="t(configGroup.title)" bordered>
    <ul class="tw-list-decimal tw-ml-3 sm:tw-ml-6">
      <div
        v-for="(question, qKey, qindex) in configGroup.questions"
        :class="{
          'tw-mt-12': qindex,
          'tw-cursor-not-allowed tw-bg-slate-100 tw-opacity-30':
            disabledC2 && qKey == 'C2_is_lifestyle_questionnaire_mandatory',
        }"
        class="sm:tw-ml-6"
      >
        <li class="tw-mb-3">
          <label>{{ t(question.label) }}</label>
          <div v-if="question.subLabel" class="tw-text-slate-500">{{ t(question.subLabel) }}</div>
        </li>
        <div
          v-for="choice of question.choices"
          class="tw-items-center tw-ml-6 tw-mr-10 tw-gap-4 tw-flex tw-mb-2"
        >
          <RadioButton
            v-if="qKey === 'C2_is_lifestyle_questionnaire_mandatory' && disabledC2"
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
            <div v-if="checkDisplayAffiliatesButton(qKey as string, choice.value)" class="tw-mt-1">
              <Button
                @click="router.push({ name: 'affiliates' })"
                :label="t('action.viewAffiliates')"
                icon="fa-solid fa-chevron-right"
                class="c-btn-pri tw-p-1"
              ></Button>
            </div>
          </div>
        </div>
        <ul v-if="question.subQuestions" class="tw-list-decimal">
          <div
            v-for="(subQuestion, sqKey) in question.subQuestions"
            :class="{ 'tw-mt-6': sqKey }"
            class="tw-ml-6"
          >
            <li class="tw-mb-2">
              <label>{{ t(subQuestion.label) }}</label>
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
          </div>
        </ul>
        <div
          v-if="question.mailChoices && checkEmailChoiceDisplay(qKey as string)"
          class="tw-mt-6 tw-ml-16"
        >
          <div class="tw-flex tw-flex-wrap tw-gap-6">
            <div
              v-for="(mailChoice, mkey) of question.mailChoices"
              class="tw-flex tw-items-center tw-gap-4"
            >
              <RadioButton
                :modelValue="checkMatchPartnerEmail(mkey as string)"
                :name="mailChoice.label"
                :value="mailChoice.value"
                disabled
              />
              <div>
                <label :for="mailChoice.label" class="tw-mb-0 tw-flex tw-flex-row">
                  {{ t(mailChoice.label) }}
                </label>
                <InputBox
                  :id="`${qKey}-${mkey}`"
                  :modelValue="mailInputBoxDisplay[mkey as keyof typeof mail]"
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
</template>
<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'

import RadioButton from 'primevue/radiobutton'
import Container from '@/components/Container.vue'
import PartnerInfo from './PartnerInfo.vue'
import Button from '@/components/Button.vue'

import { IChoice } from '@/types'
import { IPartner } from '@/types/data'
import InputBox from '@/components/InputBox.vue'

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
  const otherEmail_B2_1_1 = partnerInfo.value.B2_1_1_noti_from_modgut_to_partner_email
  const otherEmail_B4_2 = partnerInfo.value.B4_2_noti_from_affiliate_to_partner_email
  return { partnerEmail, otherEmail_B2_1_1, otherEmail_B4_2 }
})

// Displaying email in input box under radio button
const mailInputBoxDisplay = computed(() => {
  const partnerEmail = partnerInfo.value.primary_email
  const otherEmail_B2_1_1 =
    mail.value.otherEmail_B2_1_1 === partnerEmail ? '' : mail.value.otherEmail_B2_1_1
  const otherEmail_B4_2 =
    mail.value.otherEmail_B4_2 === partnerEmail ? '' : mail.value.otherEmail_B4_2
  return { partnerEmail, otherEmail_B2_1_1, otherEmail_B4_2 }
})

const disabledC2 = computed(() => {
  return partnerInfo.value.C1_is_lifestyle_questionnaire_required === false
})

// Check if mail is same as partner email
function checkMatchPartnerEmail(key: string) {
  return mail.value[key as keyof typeof mail.value] === partnerInfo.value.primary_email
}

// Check if email choice should be displayed
function checkEmailChoiceDisplay(key: string) {
  switch (key) {
    case 'B2_1_noti_recipient_org':
      return partnerInfo.value.B2_1_noti_recipient_org === 'main_partner'
    default:
      return partnerInfo.value[key as keyof IPartner]
  }
}

// Check if display affiliates button should be displayed
function checkDisplayAffiliatesButton(key: string, choiceValue: any) {
  switch (key) {
    case 'B2_1_noti_recipient_org':
      return (
        choiceValue === 'affiliate' && partnerInfo.value.B2_1_noti_recipient_org === 'affiliate'
      )
    case 'B3_1_noti_from_partner_to_affiliate_required':
      return true
    default:
      return false
  }
}

// -------------------------------------------------------
</script>
