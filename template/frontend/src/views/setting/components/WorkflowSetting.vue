<template>
  <Container v-for="(configGroup, gkey) in config" :title="t(configGroup.title)" bordered>
    <template #headerRight v-if="isEditing && gkey !== 'notification'">
      <div class="tw-flex tw-gap-2 tw-items-center tw-text-amber-500 tw-font-medium">
        <i class="fa-solid fa-info-circle"></i>
        <div>{{ t('instruction.contactModgutToEdit') }}</div>
      </div>
    </template>
    <ul class="tw-ml-3 sm:tw-ml-6">
      <div
        v-for="(question, qKey, qindex) in configGroup.questions"
        :class="{
          'tw-mt-12': qindex,
        }"
        class="sm:tw-ml-6"
      >
        <!-- Question Label and Sub Label -->
        <li class="tw-mb-3">
          <label>{{ question.index }} {{ t(question.label) }}</label>
          <div v-if="question.subLabel" class="tw-text-slate-500">{{ t(question.subLabel) }}</div>
        </li>
        <!-- Choices -->
        <div v-for="choice of question.choices" class="tw-gap-4 tw-mb-2 tw-mr-10 tw-ml-6">
          <div class="tw-items-center tw-gap-4 tw-flex">
            <RadioButton
              v-if="qKey === 'C1_1_is_lifestyle_questionnaire_mandatory' && disabledC2"
              :name="choice.label"
              :value="choice.value"
              :disabled="checkDisabledFields(qKey as string)"
            />
            <RadioButton
              v-else
              v-model="partnerInfo[qKey as keyof IPartner]"
              :name="choice.label"
              :value="choice.value"
              :disabled="checkDisabledFields(qKey as string)"
              @click="handleUpdateChainedConfig(qKey as string)"
            />
            <div>
              <label :for="choice.label" class="tw-mb-0">{{ t(choice.label) }}</label>
              <div v-if="checkDisplayAffiliatesButton(qKey as string, choice.value)">
                <Button
                  v-if="route.name !== 'addPartnerSetting'"
                  @click="router.push({ name: 'partnerInfo', query: { section: 'affiliates' } })"
                  :label="t('action.viewAffiliates')"
                  icon="fa-solid fa-chevron-right"
                  class="c-btn-pri tw-p-1 tw-mt-1"
                ></Button>
              </div>
            </div>
          </div>
          <div
            v-if="
              qKey === 'B2_noti_recipient_org' &&
              choice.value === 'affiliate' &&
              partnerInfo.B2_noti_recipient_org === 'affiliate'
            "
            class="tw-flex tw-items-center tw-gap-2 tw-ml-10 tw-mt-3"
          >
            <Checkbox
              inputId="B2_2_noti_from_modgut_to_partner_doctor"
              v-model="partnerInfo.B2_2_noti_from_modgut_to_partner_doctor"
              binary
              :disabled="checkDisabledFields('B2_2_noti_from_modgut_to_partner_doctor')"
            />
            <label for="B2_2_noti_from_modgut_to_partner_doctor" class="tw-text-xs tw-mb-0">
              {{ t('webSetting.bQ2_2') }}
            </label>
          </div>
        </div>
        <!-- Sub Questions -->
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
            <!-- Sub Question Label -->
            <li class="tw-mb-2">
              <label> {{ subQuestion.index }} {{ t(subQuestion.label) }}</label>
            </li>
            <!-- Sub Choices -->
            <div
              v-for="choice of (subQuestion.choices as IChoice[])"
              class="tw-flex tw-items-center tw-gap-4 sm:tw-ml-6 tw-mb-2"
            >
              <RadioButton
                v-if="sqKey === 'C1_1_is_lifestyle_questionnaire_mandatory'"
                v-model="partnerInfo[sqKey as keyof IPartner]"
                :name="formatLocaleLabel(choice.label)"
                :value="choice.value"
                :disabled="
                  checkDisabledFields(qKey as string) ||
                  partnerInfo.C1_is_lifestyle_questionnaire_required == false ||
                  (!isEditing && partnerInfo.C1_is_lifestyle_questionnaire_required === true) ||
                  !isAbsolutePartnerStatus
                "
              />
              <RadioButton
                v-else
                v-model="partnerInfo[sqKey as keyof IPartner]"
                :name="formatLocaleLabel(choice.label)"
                :value="choice.value"
                :disabled="checkDisabledFields(qKey as string)"
                @click="handleUpdateChainedConfig(sqKey as string)"
              />
              <label :for="formatLocaleLabel(choice.label)" class="tw-mb-0 tw-flex tw-flex-row">
                {{ formatLocaleLabel(choice.label) }}
              </label>
            </div>
            <!-- 2nd Sub Questions -->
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
                <!-- 2nd Sub Question Label -->
                <li class="tw-mb-2">
                  <label> {{ subQuestion2.index }} {{ t(subQuestion2.label) }}</label>
                </li>
                <!-- 2nd Sub Question Choices -->
                <div
                  v-for="(mailChoice, mkey) of subQuestion2.keyedChoices"
                  class="tw-flex tw-items-center tw-gap-4 sm:tw-ml-6 tw-mb-2"
                >
                  <RadioButton
                    v-model="partnerInfo[sqKey2 as keyof IPartner]"
                    :name="mailChoice.label"
                    :value="checkReportDelayDay(mkey as string, sqKey2 as keyof IPartner)"
                    :disabled="
                      checkDisabledFields(qKey as string) ||
                      partnerInfo.A1_1_is_order_noti_from_modgut_to_partner_customer_allowed ==
                        false ||
                      (!isEditing &&
                        partnerInfo.A1_1_is_order_noti_from_modgut_to_partner_customer_allowed ===
                          true) ||
                      !isAbsolutePartnerStatus
                    "
                    @click="handleUpdateChainedConfig(sqKey2 as string)"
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
                      v-model:invalid="validationState[sqKey2 as keyof IPartner].state"
                      v-model:errorMessage="validationState[sqKey2 as keyof IPartner].message"
                      type="number"
                      :allowEmpty="false"
                      readOnly
                      :disabled="(partnerInfo.A1_1_is_order_noti_from_modgut_to_partner_customer_allowed == false || (!isEditing && partnerInfo.A1_1_is_order_noti_from_modgut_to_partner_customer_allowed === true) || !partnerInfo[sqKey2 as keyof IPartner]) || !isAbsolutePartnerStatus"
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
                :disabled="checkDisabledFields(qKey as string)"
                @click="handleUpdateChainedConfig(question.answerKey as string)"
              />
              <div class="tw-h-full tw-items-start">
                <label :for="mailChoice.label" class="tw-mb-0 tw-flex tw-flex-row">
                  {{ t(mailChoice.label) }}
                </label>
                <InputBox
                  :id="`${qKey}-${mkey}`"
                  v-model="partnerInfo[mailInputBoxDisplay[mkey as keyof typeof mail] as keyof IPartner]"
                  v-model:invalid="validationState[mailInputBoxDisplay[mkey as keyof typeof mail] as keyof IPartner].state"
                  v-model:errorMessage="validationState[mailInputBoxDisplay[mkey as keyof typeof mail] as keyof IPartner].message"
                  readOnly
                  :disabled="!isEditing || !(partnerInfo[question.answerKey as keyof IPartner] == checkMatchPartnerEmail(mkey as string, question.answerKey as keyof IPartner)) || !isAbsolutePartnerStatus"
                  class="tw-w-full tw-max-w-[24rem] sm:tw-min-w-[24rem]"
                />
              </div>
            </div>
          </div>
        </div>
        <div
          v-if="FORCED_PARTNER_TYPES.includes(partnerInfo.type) && checkShownPS(qKey as string)"
          class="tw-mt-6 tw-text-slate-500 tw-text-xs tw-italic"
        >
          {{ t('common.ps') }}: {{ t('instruction.cannotChooseBecausePartnerTypes') }}
        </div>
      </div>
    </ul>
  </Container>
</template>
<script setup lang="ts">
import { computed, watch, PropType, nextTick } from 'vue'

import RadioButton from 'primevue/radiobutton'
import Checkbox from 'primevue/checkbox'
import Container from '@/components/Container.vue'
import Button from '@/components/Button.vue'
import InputBox from '@/components/InputBox.vue'

import { IChoice } from '@/types'
import { IPartner } from '@/types/data'
import { IFormValidationState } from '@/types/form'
import { SINGLE_PARTNER_TYPES, MODGUT_MANAGED_PARTNER_TYPES } from '@/defaults/partner'
import { webConfigFormConfig as config } from '../configs/webConfig.ts'

const props = defineProps({
  data: { type: Object as PropType<IPartner>, required: true },
  isEditing: { type: Boolean, default: false },
  validationState: { type: Object as PropType<IFormValidationState>, required: true },
})
const emit = defineEmits(['update:data', 'update:validationState'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useLocaleFormatter } from '@/composables/localeFormatter'
const { formatLocaleLabel } = useLocaleFormatter()

import { useRouter, useRoute } from 'vue-router'
const route = useRoute()
const router = useRouter()

// Partner Info ------------------------------------------------------------------

const partnerInfo = computed({
  get: () => props.data,
  set: (value) => emit('update:data', value),
})

// Check if partner status is absolutely active or inactive
const isAbsolutePartnerStatus = computed(() =>
  ['active', 'inactive'].includes(partnerInfo.value.status) ? true : false
)

// Mail --------------------------------------------------------------------------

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

// -------------------------------------------------------------------------------

// Disabled Field ----------------------------------------------------------------

const FORCED_PARTNER_TYPES = [...SINGLE_PARTNER_TYPES, ...MODGUT_MANAGED_PARTNER_TYPES]

// Boolean from computed for apply disabled class when the condition is met
const disabledA1_1_1 = computed(() => {
  return partnerInfo.value.A1_1_is_order_noti_from_modgut_to_partner_customer_allowed === false
})

const disabledC2 = computed(() => {
  return partnerInfo.value.C1_is_lifestyle_questionnaire_required === false
})

function checkDisabledFields(key: string) {
  if (!props.isEditing) return true
  if (!isAbsolutePartnerStatus.value) return true
  // Disable the field if the section is A or C
  if (['A', 'C'].includes(key[0])) return true
  switch (key) {
    case 'B2_noti_recipient_org':
    case 'B4_1_noti_from_affiliate_to_partner_required':
      return FORCED_PARTNER_TYPES.includes(partnerInfo.value.type)
    default:
      return false
  }
}

function checkShownPS(key: string) {
  const SHOWN_PS_KEYS = ['B2_noti_recipient_org', 'B4_1_noti_from_affiliate_to_partner_required']
  return SHOWN_PS_KEYS.includes(key)
}

// -------------------------------------------------------------------------------

// Handle Field State ------------------------------------------------------------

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
    case 'B3_noti_from_partner_to_affiliate_email':
      return true
    default:
      return false
  }
}

// -------------------------------------------------------------------------------

// Handle unsave changes ---------------------------------------------------------

import { useDirty } from '@/composables/dirty'
const { setDirty } = useDirty()
watch(
  () => [route.name, route.query.editsection],
  () => {
    if (route.name === 'partnerEdit') setDirty()
  }
)

// -------------------------------------------------------------------------------

// Chain Config ------------------------------------------------------------------

// Handle the click event of the radio button in the web setting page with the key as the parameter
async function handleUpdateChainedConfig(key: string) {
  await nextTick()
  let keyToResetValidation
  switch (key) {
    case 'A1_1_is_order_noti_from_modgut_to_partner_customer_allowed':
      if (partnerInfo.value.A1_1_is_order_noti_from_modgut_to_partner_customer_allowed) {
        partnerInfo.value.A1_1_1_day2delay_send_report = 0
      } else {
        partnerInfo.value.A1_1_1_day2delay_send_report = null
      }
      keyToResetValidation = 'A1_1_1_day2delay_send_report'
      break
    case 'A1_1_1_day2delay_send_report':
      keyToResetValidation = 'A1_1_1_day2delay_send_report'
      break
    case 'B2_noti_recipient_org':
      if (partnerInfo.value.B2_noti_recipient_org !== 'affiliate') {
        partnerInfo.value.B2_1_noti_from_modgut_to_partner_email = ' '
        partnerInfo.value.B2_2_noti_from_modgut_to_partner_doctor = false
      }
      keyToResetValidation = 'B2_1_noti_from_modgut_to_partner_email'
      break
    case 'B2_1_noti_from_modgut_to_partner_email':
      keyToResetValidation = 'B2_1_noti_from_modgut_to_partner_email'
      break
    case 'B4_1_noti_from_affiliate_to_partner_required':
      if (partnerInfo.value.B4_1_noti_from_affiliate_to_partner_required) {
        partnerInfo.value.B4_2_noti_from_affiliate_to_partner_email = ' '
      }
      keyToResetValidation = 'B4_2_noti_from_affiliate_to_partner_email'
      break
    case 'B4_2_noti_from_affiliate_to_partner_email':
      keyToResetValidation = 'B4_2_noti_from_affiliate_to_partner_email'
      break
    case 'C1_is_lifestyle_questionnaire_required':
      if (partnerInfo.value.C1_is_lifestyle_questionnaire_required) {
        partnerInfo.value.C1_1_is_lifestyle_questionnaire_mandatory = true
      } else {
        partnerInfo.value.C1_1_is_lifestyle_questionnaire_mandatory = null
      }
      break
  }
  // Reset the validation state of the specific input box
  if (keyToResetValidation) {
    props.validationState[keyToResetValidation].state = false
    props.validationState[keyToResetValidation].message = ''
    emit('update:validationState', props.validationState)
  }
}

// -------------------------------------------------------------------------------
</script>
