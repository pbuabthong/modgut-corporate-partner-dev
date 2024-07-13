<template>
  <div>
    <Container
      :title="
        t(
          profileType == 'minor'
            ? 'title.minorInfo'
            : profileType == 'parent'
            ? 'title.parentInfo'
            : 'title.customerInfo'
        )
      "
      bordered
      :canCollapse="profileType == 'parent' && route.name != 'registerNewParent'"
    >
      <template #headerRight>
        <slot name="headerRight">
          <div
            v-if="profileType == 'parent' && route.name != 'registerNewParent'"
            class="tw-flex tw-items-center tw-gap-2"
          >
            <Button
              v-if="data?.hn"
              @click="
                router.push({
                  name: 'customerInfo',
                  params: { id: data.id },
                  query: { section: 'info' },
                })
              "
              :label="t('title.parentProfile')"
              icon="fa-solid fa-circle-info"
              buttonType="rightSlash"
              rounded
              :disabled="disabledButton"
              :class="{ 'tw-hidden': isHiddenButton }"
              class="c-btn-pri"
            ></Button>
          </div>
          <div v-else class="tw-flex tw-items-center tw-gap-2">
            <Button
              @click="router.push({ query: { section: 'consent' } })"
              :label="t('title.consent')"
              icon="fa-solid fa-file-pdf"
              buttonType="rightSlash"
              rounded
              :disabled="disabledButton"
              :class="{ 'tw-hidden': isHiddenButton }"
              class="c-btn-pri"
            ></Button>
            <Button
              @click="router.push({ name: 'editCustomerInfo', params: { id: route.params.id } })"
              :label="t('action.editProfile')"
              icon="fa-solid fa-edit"
              buttonType="rightSlash"
              rounded
              :disabled="disabledButton || disabledEditButton || isDifferentAffiliate"
              :class="{ 'tw-hidden': isHiddenButton }"
              class="c-btn-pri"
              v-tooltip.top="
                isDifferentAffiliate ? t('instruction.noRightToEditCustomer') : undefined
              "
            ></Button>
          </div>
        </slot>
      </template>
      <div class="tw-grid tw-grid-cols-12 tw-gap-3">
        <template v-for="(field, key) in form">
          <div v-if="key === 'nationality'" :class="field.span" class="tw-my-3">
            <label>
              {{ t(field.label) }}
              <span class="tw-text-rose-500"> *</span>
            </label>
            <div class="tw-flex tw-items-center tw-gap-6">
              <div>
                <RadioButton
                  v-model="formData[field.dataKey]"
                  inputId="nation-thai"
                  name="nation"
                  value="Thai"
                  :disabled="
                    getDisabledConstraints(field.disabled, field.dataKey) ||
                    (profileType == 'parent' && route.name != 'registerNewParent')
                  "
                />
                <label for="nation-thai" class="tw-mb-0 tw-ml-2">{{ t('common.thai') }}</label>
              </div>
              <div>
                <RadioButton
                  v-model="formData[field.dataKey]"
                  inputId="nation-other"
                  name="nation"
                  :value="otherNationalityValue"
                  :disabled="getDisabledConstraints(field.disabled, field.dataKey)"
                />
                <label for="nation-other" class="tw-mb-0 tw-ml-2">{{ t('common.other') }}</label>
              </div>
            </div>
            <InputBox
              v-if="formData.nationality !== 'Thai'"
              v-model="formData.nationality"
              id="nationality-other"
              type="dropdown"
              :options="PROFILE_NATIONALITY_OTHER_CHOICES"
              showFilter
              v-model:invalid="validationState.nationality.state"
              v-model:errorMessage="validationState.nationality.message"
              :readOnly="!editable"
              :disabled="
                getDisabledConstraints(field.disabled, field.dataKey) ||
                (profileType == 'parent' && route.name != 'registerNewParent')
              "
              class="tw-mt-3"
            />
          </div>
          <div
            v-else-if="['pref_lang', 'notify_lang'].includes(key as string)"
            :class="field.span"
            class="tw-my-3"
          >
            <label>
              {{ t(field.label) }}
              <span class="tw-text-rose-500"> *</span>
            </label>
            <div class="tw-flex tw-items-center tw-gap-6">
              <div>
                <RadioButton
                  v-model="formData[field.dataKey]"
                  :inputId="`${key}-thai`"
                  :name="(key as string)"
                  value="thai"
                  :disabled="
                    getDisabledConstraints(field.disabled, field.dataKey) ||
                    (profileType == 'parent' && route.name != 'registerNewParent') || // Disable if it's a parent profile
                    (key === 'pref_lang' && formData.nationality !== 'Thai') // Disable pref_lang if nationality is not Thai
                  "
                />
                <label :for="`${key}-thai`" class="tw-mb-0 tw-ml-2">{{ t('common.thai') }}</label>
              </div>
              <div>
                <RadioButton
                  v-model="formData[field.dataKey]"
                  :inputId="`${key}-english`"
                  :name="(key as string)"
                  value="english"
                  :disabled="
                    getDisabledConstraints(field.disabled, field.dataKey) ||
                    (profileType == 'parent' && route.name != 'registerNewParent')
                  "
                />
                <label :for="`${key}-english`" class="tw-mb-0 tw-ml-2">
                  {{ t('common.english') }}
                </label>
              </div>
            </div>
          </div>
          <InputBox
            v-else-if="key === 'gender'"
            :modelValue="formData[field.dataKey] && t(`gender.${formData[field.dataKey]}`)"
            :id="(key as string)"
            :label="formatLabel(field)"
            :type="formatType(field)"
            disabled
            :class="field.span"
          />
          <InputBox
            v-else
            v-model="formData[field.dataKey]"
            :id="(key as string)"
            :label="formatLabel(field)"
            :type="formatType(field)"
            :options="field.options"
            :showFilter="field.showFilter"
            :isI18n="field.isI18n"
            :lqPresent="field.lqPresent"
            :mask="field.mask"
            :required="field.required"
            :readOnly="!editable"
            :disabled="
              getDisabledConstraints(field.disabled, field.dataKey) ||
              (profileType == 'parent' && route.name != 'registerNewParent')
            "
            :helpText="getHelpText(field.dataKey)"
            :badge="field.badge"
            :badgeTooltip="field.badgeTooltip"
            v-model:invalid="validationState[field.dataKey].state"
            v-model:errorMessage="validationState[field.dataKey].message"
            @blur="emit('inputBlur', key)"
            :class="field.span"
          />
        </template>
      </div>
      <div class="tw-text-slate-500 tw-mt-6">
        <div class="tw-underline">{{ t('common.annotation') }}</div>
        <div>1 — {{ t('instruction.findExistingIDCard') }}</div>
        <div>2 — {{ t('instruction.findExistingName') }}</div>
      </div>
    </Container>
    <CustomerExisting
      v-if="!isConfirm && !isEdit && editable"
      :formData="formData"
      @check="$emit('checkExisting')"
      @selectExisting="handleSelectedExisting"
      class="tw-z-50 tw-fixed"
    />
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed, reactive, ref, watch } from 'vue'
import { ValidationError } from 'joi'

import InputBox from '@/components/InputBox.vue'
import RadioButton from 'primevue/radiobutton'
import Container from '@/components/Container.vue'
import CustomerExisting from './CustomerExisting.vue'

import { ICustomerProfile, IParentProfile, NameTitle, ProfileType } from '@/types/data'

import { CUSTOMER_PROFILE_FORM_INIT_STATE, PROFILE_NATIONALITY_OTHER_CHOICES } from '@/defaults'

const props = defineProps({
  data: {
    type: Object as PropType<ICustomerProfile | IParentProfile>,
    default: JSON.parse(JSON.stringify(CUSTOMER_PROFILE_FORM_INIT_STATE)),
  },
  validationError: { type: Object as PropType<ValidationError> },
  editable: { type: Boolean, default: false },
  isIncompleteProfile: { type: Boolean, default: false },
  isConfirm: { type: Boolean, default: false },
  isEdit: { type: Boolean, default: false },
  profileType: { type: String as PropType<ProfileType>, default: 'adult' },
  isDifferentAffiliate: { type: Boolean, default: true },
})
const emit = defineEmits(['update:data', 'checkExisting', 'selectExisting', 'inputBlur'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

// Set initial data
const formData = computed(
  () => props.data || JSON.parse(JSON.stringify(CUSTOMER_PROFILE_FORM_INIT_STATE))
)

// Watch for changes in formData and emit update event on props change
watch(
  formData,
  (newValue) => {
    emit('update:data', newValue)
  },
  { deep: true }
)

// Form Config ----------------------------------------------

import { adultConfig, minorConfig, parentConfig } from '../configs/customerConfig'

// check type of customer
const profileType = computed(() => {
  const data = props.data as ICustomerProfile | IParentProfile
  if (
    route.name === 'registerNewMinor' ||
    props.profileType === 'minor' ||
    ('parent_id' in data && data.parent_id)
  ) {
    return 'minor'
  } else if (route.name === 'registerNewMinor' || props.profileType === 'parent') {
    return 'parent'
  } else {
    return 'adult'
  }
})

const form = computed(() => {
  switch (profileType.value) {
    case 'minor':
      return minorConfig
    case 'parent':
      return parentConfig
    case 'adult':
      return adultConfig
  }
})
const NAME_KEYS = ['first_name', 'last_name', 'middle_name']

const otherNationalityValue = computed(() => {
  if (formData.value.nationality === 'Thai') return ''
  return formData.value.nationality
})

// Get constraints to disable fields
const EDITABLE_IN_CONFIRMS_MINOR = ['religion', 'weight', 'height']

const EDITABLE_IN_CONFIRMS_ADULT = EDITABLE_IN_CONFIRMS_MINOR.concat([
  'pref_lang',
  'title',
  'first_name',
  'middle_name',
  'last_name',
  'inter_call_code',
  'mobile',
])

const EDITABLE_IN_EDITS = EDITABLE_IN_CONFIRMS_ADULT.concat(['notify_lang', 'dob'])

function getDisabledConstraints(disabled: boolean | undefined, dataKey: string) {
  // Check disabled fields from constraint keys
  // On confirming incomplete profile, enable like the edit page
  let confirmConstraints = false
  if (!props.isConfirm) confirmConstraints = false
  else if (props.isIncompleteProfile) confirmConstraints = !EDITABLE_IN_EDITS.includes(dataKey)
  else if (profileType.value === 'adult')
    confirmConstraints = !EDITABLE_IN_CONFIRMS_ADULT.includes(dataKey)
  else confirmConstraints = !EDITABLE_IN_CONFIRMS_MINOR.includes(dataKey)

  // Check disabled fields from edit keys
  const editConstraints = props.isEdit && !EDITABLE_IN_EDITS.includes(dataKey)

  // Return disabled if any constraints are met
  return disabled || !props.editable || isExisting.value || confirmConstraints || editConstraints
}

// -----------------------------------------------------------

// Auto calculation ------------------------------------------

import { getAge, getBMI, getGender } from '@/utils/profile'

// [Preferred Language] from the nationality
watch(
  () => formData.value.nationality,
  () => {
    if (formData.value.nationality !== 'Thai') formData.value.pref_lang = 'english'
  },
  { immediate: true }
)

// [BMI] from weight and height
watch(
  () => [formData.value.weight, formData.value.height],
  () => {
    if (!formData.value.weight || !formData.value.height) return
    formData.value.bmi = getBMI(formData.value.weight, formData.value.height)
  }
)

// [Gender] from title
watch(
  () => formData.value.title,
  () => {
    if (!formData.value.title) return
    formData.value.gender = getGender(formData.value.title as NameTitle)
  }
)

// [Age] from birthdate
watch(
  () => formData.value.dob,
  () => {
    if (!formData.value.dob) return 0
    formData.value.age = formData.value.age || getAge(formData.value.dob)
  }
)

// -----------------------------------------------------------

// Validation ------------------------------------------------

import { IFormValidationState } from '@/types/form'
import { getInvalidKeys, setFormValidationStates } from '@/utils/form'

const dataKeys = Object.keys(CUSTOMER_PROFILE_FORM_INIT_STATE)
const validationState = reactive<IFormValidationState>(setFormValidationStates(dataKeys))

watch(
  () => props.validationError,
  (ve: ValidationError | undefined) => {
    if (!ve) return Object.assign(validationState, setFormValidationStates(dataKeys))
    const invalidKeys = getInvalidKeys(ve)
    invalidKeys.forEach((k) => {
      validationState[k as string].state = true
      const message = ve.details.find((d) => d.context?.label === k)?.message
      validationState[k as string].message = message as string
    })
  }
)

// Reset validation on change
watch(
  () => formData.value.nationality,
  () => {
    NAME_KEYS.forEach((key) => {
      validationState[key].state = false
      validationState[key].message = ''
    })
  }
)

// ------------------------------------------------------------

// Existing Customer ------------------------------------------

import { useCustomer } from '@/composables/customer'
const { getCustomerInfo } = useCustomer()

const isExisting = ref(false)

// Handle existing customer selection
async function handleSelectedExisting(id: number) {
  isExisting.value = true
  // Get customer information and clear out the HN due to different affiliate
  const result = await getCustomerInfo(id)
  result.hn = formData.value.hn
  // Update form data
  Object.assign(formData.value, result)
  // Emit update event
  emit('selectExisting')
  // Store edited customer profile
}

// -----------------------------------------------------------

// Utility ---------------------------------------------------
import { storedCustomer } from '@/stores/kitRegistration'
function getHelpText(key: keyof ICustomerProfile) {
  if (key == 'hn') return t('instruction.hnLength')
  if (key == 'mobile') return t('instruction.mobileWithZero')
  if (!NAME_KEYS.includes(key)) return
  if (
    (formData.value.pref_lang === 'thai' && props.profileType !== 'parent') ||
    (storedCustomer.value.pref_lang === 'thai' &&
      props.profileType == 'parent' &&
      formData.value.nationality == 'Thai')
  )
    return t('instruction.thaiNameCauseMinor')
  return t('instruction.englishNameCauseMinor')
}

const isHiddenButton = computed(() => {
  const HIDDEN_ROUTE_NAMES = [
    'registerNewAdult',
    'registerNewMinor',
    'registerNewParent',
    'registerKitConfirmProfile',
    'editCustomerInfo',
  ]
  if (HIDDEN_ROUTE_NAMES.includes(route.name as string)) return true
})

const disabledButton = computed(() => {
  // Disabled if there's no customer data yet
  return !props.data?.identification_card_number
})

// -----------------------------------------------------------

// Formatter -------------------------------------------------

// TODO: better field type
function formatLabel(field: any) {
  if (field.dataKey === 'identification_card_number') {
    return formData.value.nationality === 'Thai' ? t('title.citizenId') : t('title.passportNumber')
  }
  return t(field.label)
}

function formatType(field: any) {
  if (field.dataKey === 'identification_card_number') {
    return formData.value.nationality === 'Thai' ? field.type : 'text'
  }
  return field.type
}

// -----------------------------------------------------------

// Report Button ---------------------------------------------

import { accountAuthStore } from '@/stores/auth'

const disabledEditButton = computed(() => !accountAuthStore.permissions.includes('edit_customer'))

// -----------------------------------------------------------
</script>
