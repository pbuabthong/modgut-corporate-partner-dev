<template>
  <div>
    <Container :title="t('title.healthInfo')" type="2Columns" bordered showAsColOnMd>
      <template #left>
        <div class="tw-mb-6">
          <label class="tw-font-medium">{{ t('title.healthUnderlyingDiseases') }}</label>
          <div class="tw-flex tw-items-center tw-gap-6 tw-pt-3">
            <div>
              <RadioButton
                v-model="having.underlyingDiseases"
                inputId="disease-true"
                name="disease"
                :value="true"
                :disabled="!editable"
              />
              <label for="disease-true" class="tw-mb-0 tw-ml-2">{{ t('common.yes') }}</label>
            </div>
            <div>
              <RadioButton
                v-model="having.underlyingDiseases"
                inputId="disease-false"
                name="disease"
                :value="false"
                :disabled="!editable"
              />
              <label for="disease-false" class="tw-mb-0 tw-ml-2">{{ t('common.no') }}</label>
            </div>
            <div>
              <RadioButton
                v-model="having.underlyingDiseases"
                inputId="disease-notspecified"
                name="disease"
                value=""
                :disabled="!editable"
              />
              <label for="disease-notspecified" class="tw-mb-0 tw-ml-2">
                {{ t('common.notSpecified') }}
              </label>
            </div>
          </div>
          <div v-if="validationState.underlying_diseases.state" class="tw-text-rose-500 tw-mt-3">
            <i class="fa-solid fa-circle-exclamation tw-mr-1"></i>
            {{ t(validationState.underlying_diseases.message) }}
          </div>
        </div>
        <template v-if="having.underlyingDiseases">
          <div v-for="(en, th) in health.underlyingDiseases" class="tw-mb-2">
            <Checkbox
              v-model="haveList.underlyingDiseases"
              :inputId="en"
              :value="th"
              name="underlyingDiseases"
              :disabled="!editable"
            />
            <label :for="en" class="tw-mb-0 tw-ml-3">
              {{ convertToAPATitleCase(t('template', { en, th })) }}
            </label>
          </div>
          <div class="sm:tw-mb-2">
            <Checkbox
              v-model="havingOther.underlyingDiseases"
              inputId="disease-other"
              :binary="true"
              :disabled="!editable"
            />
            <label for="disease-other" class="tw-mb-0 tw-ml-3">
              {{ convertToAPATitleCase(t('common.other')) }}
            </label>
            <InputBox
              v-if="havingOther.underlyingDiseases"
              v-model="otherInput.underlyingDiseases"
              type="tags"
              id="underlyingDiseases-other-input"
              :tags="otherList.underlyingDiseases"
              :placeholder="!haveUnderlying ? t('instruction.inputUnderlying') : undefined"
              v-model:invalid="validationState.other_underlying_diseases.state"
              v-model:errorMessage="validationState.other_underlying_diseases.message"
              @onPressEnter="handleOtherInput"
              @onTagRemove="handleOtherRemove"
              :disabled="!editable"
              :helpText="editable ? t('instruction.pressEnterAfterTypingUnderlyingDisease') : ''"
              :label="t('title.healthOtherUnderlyingDiseases')"
              class="tw-mt-5"
            />
          </div>
        </template>
      </template>
      <template #right>
        <div class="tw-mb-6">
          <label class="tw-font-medium">{{ t('title.healthAbnormalities') }}</label>
          <div class="tw-flex tw-items-center tw-gap-6 tw-pt-3">
            <div>
              <RadioButton
                v-model="having.abnormalities"
                inputId="abnormal-true"
                name="abnormal"
                :value="true"
                :disabled="!editable"
              />
              <label for="abnormal-true" class="tw-mb-0 tw-ml-2">{{ t('common.yes') }}</label>
            </div>
            <div>
              <RadioButton
                v-model="having.abnormalities"
                inputId="abnormal-false"
                name="abnormal"
                :value="false"
                :disabled="!editable"
              />
              <label for="abnormal-false" class="tw-mb-0 tw-ml-2">{{ t('common.no') }}</label>
            </div>
            <div>
              <RadioButton
                v-model="having.abnormalities"
                inputId="abnormal-notspecified"
                name="abnormal"
                value=""
                :disabled="!editable"
              />
              <label for="abnormal-notspecified" class="tw-mb-0 tw-ml-2">{{
                t('common.notSpecified')
              }}</label>
            </div>
          </div>
          <div v-if="validationState.abnormalities.state" class="tw-text-rose-500 tw-mt-3">
            <i class="fa-solid fa-circle-exclamation tw-mr-1"></i>
            {{ t(validationState.abnormalities.message) }}
          </div>
        </div>
        <template v-if="having.abnormalities">
          <div v-for="(en, th) in health.abnormalities" class="tw-mb-2">
            <Checkbox
              v-model="haveList.abnormalities"
              :inputId="en"
              :value="th"
              name="abnormalities"
              :disabled="!editable"
            />
            <label :for="en" class="tw-mb-0 tw-ml-3">
              {{ convertToAPATitleCase(t('template', { en, th })) }}
            </label>
          </div>
          <div class="tw-mb-2">
            <Checkbox
              v-model="havingOther.abnormalities"
              inputId="abnormal-other"
              :binary="true"
              :disabled="!editable"
            />
            <label for="abnormal-other" class="tw-mb-0 tw-ml-3">
              {{ convertToAPATitleCase(t('common.other')) }}
            </label>
            <InputBox
              v-if="havingOther.abnormalities"
              v-model="otherInput.abnormalities"
              type="tags"
              id="abnormalities-other-input"
              :tags="otherList.abnormalities"
              :placeholder="!haveAbnormalities ? t('instruction.inputAbnormalities') : undefined"
              v-model:invalid="validationState.other_abnormalities.state"
              v-model:errorMessage="validationState.other_abnormalities.message"
              @onPressEnter="handleOtherInput"
              @onTagRemove="handleOtherRemove"
              :disabled="!editable"
              :helpText="editable ? t('instruction.pressEnterAfterTypingAbnormalities') : ''"
              :label="t('title.healthOtherAbnormalities')"
              class="tw-mt-5"
            />
          </div>
        </template>
      </template>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed, reactive, watch, ref, nextTick } from 'vue'
import { ValidationError } from 'joi'
import { ICustomerProfile } from '@/types/data'

import Checkbox from 'primevue/checkbox'
import RadioButton from 'primevue/radiobutton'
import Container from '@/components/Container.vue'
import InputBox from '@/components/InputBox.vue'

import { convertToAPATitleCase } from '@/utils/string'

interface ICustomerHealth {
  underlyingDiseases: string[]
  abnormalities: string[]
}

const props = defineProps({
  data: { type: Object as PropType<ICustomerProfile>, required: true },
  validationError: { type: Object as PropType<ValidationError> },
  editable: { type: Boolean, default: false },
})
const emit = defineEmits(['update:data', 'update:validationError'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Health data

import health from '../configs/health.json'
import {
  extractOtherHealthData,
  formatHealthData,
  formatNullHealthData,
  formatEmptyHealthData,
  formatOtherHealthData,
  simplifyHealthData,
} from '@/utils/profile'

interface IHealthHaving {
  underlyingDiseases: boolean | ''
  abnormalities: boolean | ''
}

const haveUnderlying = computed(() => !!otherList.underlyingDiseases.length)
const haveAbnormalities = computed(() => !!otherList.abnormalities.length)
const having = reactive<IHealthHaving>({ underlyingDiseases: true, abnormalities: true })
const haveList = reactive<ICustomerHealth>({ underlyingDiseases: [], abnormalities: [] })
const havingOther = reactive({ underlyingDiseases: false, abnormalities: false })
const otherList = reactive<ICustomerHealth>({ underlyingDiseases: [], abnormalities: [] })

// Props <> Data Watcher --------------------------

const completelyFilled = ref(true)

watch(
  () => [
    props.data.have_underlying_disease,
    props.data.have_abnormality,
    props.data.underlying_diseases,
    props.data.other_underlying_diseases,
    props.data.abnormalities,
    props.data.other_abnormalities,
  ],
  () => {
    // Check other abnormalities and underlying diseases to determine if they are filled
    if (props.data.other_underlying_diseases) props.data.have_other_underlying_diseases = true
    if (props.data.other_abnormalities) props.data.have_other_abnomalities = true
    assignData()
  }
)

// Watch for changes in health data and update profile
watch([haveList, having, otherList, havingOther], () => {
  if (!completelyFilled.value) return
  checkReset() // Reset health data if `having` is false
  props.data.have_underlying_disease = formatEmptyHealthData(having.underlyingDiseases)
  props.data.underlying_diseases = formatHealthData(
    haveList.underlyingDiseases,
    'underlyingDiseases'
  )
  props.data.other_underlying_diseases = formatOtherHealthData(otherList.underlyingDiseases)
  props.data.have_abnormality = formatEmptyHealthData(having.abnormalities)
  props.data.abnormalities = formatHealthData(haveList.abnormalities, 'abnormalities')
  props.data.other_abnormalities = formatOtherHealthData(otherList.abnormalities)
  props.data.have_other_underlying_diseases = havingOther.underlyingDiseases
  props.data.have_other_abnomalities = havingOther.abnormalities
  emit('update:data', props.data)
})

watch(
  () => [otherList.underlyingDiseases, otherList.abnormalities],
  (val) => {
    if (val[0].length) havingOther.underlyingDiseases = true
    if (val[1].length) havingOther.abnormalities = true
  }
)

function checkReset() {
  if (!having.underlyingDiseases) {
    haveList.underlyingDiseases = []
    otherList.underlyingDiseases = []
    havingOther.underlyingDiseases = false
  }
  if (!having.abnormalities) {
    haveList.abnormalities = []
    otherList.abnormalities = []
    havingOther.abnormalities = false
  }
}

// Assign data from profile to health
async function assignData() {
  // Block formatter from running while assigning data
  completelyFilled.value = false
  having.underlyingDiseases = formatNullHealthData(props.data.have_underlying_disease)
  having.abnormalities = formatNullHealthData(props.data.have_abnormality)
  haveList.underlyingDiseases = simplifyHealthData(props.data.underlying_diseases)
  haveList.abnormalities = simplifyHealthData(props.data.abnormalities)
  otherList.underlyingDiseases = extractOtherHealthData(props.data.other_underlying_diseases)
  otherList.abnormalities = extractOtherHealthData(props.data.other_abnormalities)
  if (!props.editable) {
    havingOther.underlyingDiseases = props.data.other_underlying_diseases !== null
    havingOther.abnormalities = props.data.other_abnormalities !== null
  }
  // Unblock formatter
  await nextTick()
  completelyFilled.value = true
}
assignData()

// -----------------------------------------------------------

// Validation -----------------------------------------------

// Reset validation on change
watch(
  () => [
    haveList.abnormalities,
    having.abnormalities,
    otherList.abnormalities,
    havingOther.abnormalities,
  ],
  () => {
    validationState.abnormalities.state = false
    validationState.abnormalities.message = ''
  }
)
watch(
  () => [
    haveList.underlyingDiseases,
    having.underlyingDiseases,
    otherList.underlyingDiseases,
    havingOther.underlyingDiseases,
  ],
  () => {
    validationState.underlying_diseases.state = false
    validationState.underlying_diseases.message = ''
  }
)
watch(
  () => [havingOther.underlyingDiseases, havingOther.abnormalities],
  () => {
    validationState.other_underlying_diseases.state = false
    validationState.other_underlying_diseases.message = ''
    validationState.other_abnormalities.state = false
    validationState.other_abnormalities.message = ''
  }
)

import { IFormValidationState } from '@/types/form'
import { getInvalidKeys, setFormValidationStates } from '@/utils/form'
import { CUSTOMER_PROFILE_FORM_INIT_STATE } from '@/assets/default'
const dataKeys = Object.keys(CUSTOMER_PROFILE_FORM_INIT_STATE)
const validationState = reactive<IFormValidationState>(setFormValidationStates(dataKeys))
watch(
  () => props.validationError,
  (ve: ValidationError | undefined) => {
    if (!ve) return
    const invalidKeys = getInvalidKeys(ve)
    invalidKeys.forEach((k) => {
      validationState[k as string].state = true
      const message = ve.details.find((d) => d.context?.label === k)?.message
      validationState[k as string].message = message as string
    })
  }
)

// -----------------------------------------------------------

// Handle input of other underlying diseases and abnormalities
const otherInput = reactive({ underlyingDiseases: undefined, abnormalities: undefined })
function handleOtherInput(e: KeyboardEvent) {
  const target = e.target as HTMLInputElement
  const key = target.id.split('-')[0] as keyof typeof otherInput
  if (!target.value) return
  if (otherList[key].includes(target.value)) return
  otherList[key].push(target.value)
  otherInput[key] = undefined
}

// Handle remove tag of other underlying diseases and abnormalities
function handleOtherRemove(_: string, index: number, id: string) {
  const key = id.split('-')[0] as keyof ICustomerHealth
  otherList[key].splice(index, 1)
}
</script>
