<template>
  <div :class="{ 'p-read-only': readOnly }">
    <template v-if="type === 'floatLabel'">
      <div class="tw-relative tw-h-12 tw-border tw-rounded-md tw-pt-5 tw-pb-2">
        <div
          :class="{ '-tw-mt-3': !data }"
          class="p-float-label focus-within:tw-mt-0 tw-duration-150"
        >
          <InputText
            :id="id"
            v-model="data"
            size="small"
            :disabled="disabled"
            :class="{ 'p-invalid': invalid }"
            class="p-outline-none tw-border-0 tw-w-full tw-p-0 tw-pl-3"
          />
          <label :for="id" class="tw-leading-6 tw-w-11/12 tw-flex tw-gap-1">
            <div class="tw-truncate">{{ placeholder }}</div>
            <span v-if="required" class="tw-text-rose-500">*</span>
          </label>
        </div>
      </div>
    </template>
    <template v-else-if="type === 'floatLabelDropdown'">
      <div class="tw-relative tw-h-12 tw-border tw-rounded-md tw-flex tw-flex-col tw-px-2 tw-py-1">
        <label class="tw-text-slate-500 tw-text-xs">
          {{ placeholder }}
          <span v-if="required" class="tw-text-rose-500">*</span>
        </label>
        <Dropdown
          v-model="data"
          :options="options"
          optionLabel="label"
          optionValue="value"
          :disabled="disabled"
          :showClear="showClear"
          :class="{ 'p-invalid': invalid }"
          class="tw-w-full -tw-mt-2 p-padding-none p-outline-none p-trigger-right tw-border-none"
        />
      </div>
    </template>
    <template v-else-if="type === 'dropdown'">
      <label>
        {{ label }}
        <span v-if="required" class="tw-text-rose-500">*</span>
      </label>
      <ReadOnlyInput v-if="!modelValue && readOnly" :id="id" :data="data" :invalid="invalid" />
      <Dropdown
        v-else
        v-model="data"
        :inputId="id"
        :options="formatI18nOptions(options)"
        optionLabel="label"
        optionValue="value"
        :filter="showFilter"
        :disabled="disabled"
        :showClear="showClear"
        :class="{ 'p-invalid': invalid }"
        class="tw-w-full"
      />
    </template>
    <template v-else-if="type === 'multiSelect'">
      <label>
        {{ label }}
        <span v-if="required" class="tw-text-rose-500">*</span>
      </label>
      <MultiSelect
        v-model="data"
        :options="filteredGroupOptions"
        optionLabel="label"
        optionValue="value"
        :optionGroupLabel="optionGroupLabel"
        :optionGroupChildren="optionGroupChildren"
        optionDisabled="disabled"
        :showToggleAll="false"
        :placeholder="placeholder"
        :filter="showFilter"
        :disabled="disabled"
        panelClass="c-multiselect-radio"
        scrollHeight="50vh"
        :class="{ 'p-invalid': invalid }"
        class="tw-w-full"
        :selection-limit="selectionLimit"
      />
    </template>
    <template v-else-if="type === 'tags'">
      <label class="tw-font-medium tw-mb-3">
        {{ label }}
        <span v-if="required" class="tw-text-rose-500">*</span>
      </label>
      <label
        :for="id"
        :class="{ 'tw-border-rose-500': invalid }"
        class="tw-block tw-border tw-rounded-lg tw-p-3 tw-mt-2 tw-mb-0 tw-cursor-text"
      >
        <Tags
          :texts="tags"
          :showEmpty="disabled"
          :interactable="!disabled"
          @interact="(t, i) => !disabled && emit('onTagRemove', t, i, id)"
        >
          <template #tail>
            <div class="tw-flex tw-items-center tw-flex-grow">
              <span v-if="tags.length && !disabled" :class="{ 'tw-ml-1 tw-mr-3': tags.length }">
                <i class="fa-solid fa-plus tw-text-slate-500"></i>
              </span>
              <input
                :id="id"
                v-model="data"
                type="text"
                @keypress.enter="(e) => emit('onPressEnter', e)"
                :placeholder="placeholder"
                :disabled="disabled"
                class="tw-w-full focus:tw-outline-none"
              />
            </div>
          </template>
        </Tags>
      </label>
    </template>
    <template v-else-if="type === 'radio'">
      <label class="tw-font-medium tw-mb-3">
        {{ label }}
        <span v-if="required" class="tw-text-rose-500">*</span>
      </label>
      <div
        v-for="(option, index) in options"
        :class="{ 'tw-mt-2': index }"
        class="tw-flex tw-itesm-center"
      >
        <RadioButton
          v-model="data"
          :inputId="`${id}-${index}`"
          :name="id"
          :value="option.value"
          :disabled="disabled"
        />
        <div class="tw-mb-0 tw-ml-2">
          <label :for="`${id}-${index}`">
            {{ option.label }}
            <sup v-show="option.superscript">{{ getSuperscriptNumber(option) }}</sup>
          </label>
          <img v-if="option.image" :src="option.image" class="tw-rounded" />
        </div>
      </div>
    </template>
    <template v-else-if="type === 'checkbox'">
      <label class="tw-font-medium tw-mb-3">
        {{ label }}
        <span v-if="required" class="tw-text-rose-500">*</span>
      </label>
      <div v-for="(option, index) in options" :class="{ 'tw-mt-2': index }">
        <Checkbox
          v-model="data"
          :inputId="`${id}-${index}`"
          :name="id"
          :value="option.value"
          :disabled="disabled"
        />
        <label :for="`${id}-${index}`" class="tw-mb-0 tw-ml-2">{{ option.label }}</label>
      </div>
    </template>
    <template v-else>
      <label :for="id" class="tw-flex tw-gap-1">
        <div class="tw-flex">
          {{ label }}
          <span v-if="required" class="tw-text-rose-500">*</span>
        </div>
        <div
          v-if="badge"
          v-tooltip="{ value: badgeTooltip && t(badgeTooltip) }"
          class="tw-ml-1 tw-text-xs tw-min-w-[1.5rem] tw-max-h-[1.5rem] tw-bg-slate-200 tw-rounded-lg tw-flex tw-items-center tw-justify-center"
        >
          {{ badge }}
        </div>
      </label>
      <InputGroup>
        <InputGroupAddon v-if="prefixAddon" class="tw-px-6">{{ prefixAddon }}</InputGroupAddon>
        <ReadOnlyInput v-if="!modelValue && readOnly" :id="id" :data="data" :invalid="invalid" />
        <template v-else>
          <InputNumber
            v-if="type === 'number'"
            :id="id"
            type="number"
            v-model="data"
            :disabled="disabled"
            :class="{ 'p-invalid': invalid }"
            class="p-w-full"
            :allowEmpty="allowEmpty"
          />
          <Calendar
            v-else-if="type === 'date'"
            :input-id="id"
            :modelValue="formatDate(data)"
            @update:modelValue="(val:any) => (data = val)"
            @blur="emit('blur')"
            :dateFormat="DEFAULT_DATE_PRIMEVUE_FORMAT"
            :maxDate="lqPresent ? new Date() : undefined"
            showIcon
            :disabled="disabled"
            :class="{ 'p-invalid': invalid }"
            class="tw-flex-1"
          />
          <InputMask
            v-else-if="type === 'mask'"
            :id="id"
            v-model="data"
            :mask="mask"
            :placeholder="placeholder"
            :disabled="disabled"
            unmask
            @keydown="(e) => ((e as KeyboardEvent).key === 'Enter') ? emit('onPressEnter', e) : undefined"
            @blur="emit('blur')"
            :class="{ 'p-invalid': invalid }"
            class="tw-flex-1"
          />
          <div v-else-if="type === 'password'" class="p-inputgroup tw-flex-1">
            <InputText
              :id="id"
              v-model="data"
              :type="showPassword ? 'text' : 'password'"
              :placeholder="placeholder"
              :disabled="disabled"
              @keypress.enter="(e) => emit('onPressEnter', e)"
              :class="{ 'p-invalid': invalid }"
              class="tw-flex-1"
            />
            <span
              @click="showPassword = !showPassword"
              class="p-inputgroup-addon tw-cursor-pointer"
            >
              <span v-show="showPassword">
                <i class="fa-solid fa-eye-slash"></i>
              </span>
              <span v-show="!showPassword">
                <i class="fa-solid fa-eye"></i>
              </span>
            </span>
          </div>
          <InputText
            v-else
            :id="id"
            type="text"
            v-model="data"
            :placeholder="placeholder"
            :maxlength="maxLength"
            :disabled="disabled"
            @keypress.enter="(e) => emit('onPressEnter', e)"
            @blur="emit('blur')"
            :class="{ 'p-invalid': invalid }"
            class="tw-flex-1"
          />
        </template>
        <InputGroupAddon v-if="suffixAddon" class="tw-px-6">{{ suffixAddon }}</InputGroupAddon>
        <slot name="suffixButton"></slot>
        <template v-if="caseConverter && !disabled">
          <Button @click="handleConvertCase" class="tw-text-sm c-btn-pri">
            <i class="fa-solid fa-text-height"></i>
          </Button>
        </template>
      </InputGroup>
    </template>
    <div v-if="helpText" class="tw-text-slate-500 tw-text-xs tw-mt-3 tw-italic">
      {{ helpText }}
    </div>
    <div v-if="invalid && errorMessage" class="tw-text-rose-500 tw-text-xs tw-mt-3">
      <i class="fa-solid fa-circle-exclamation tw-mr-1"></i>
      {{ t(errorMessage) }}
    </div>
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed, onMounted, ref } from 'vue'
import { formatDate } from '@/utils/date'

import InputGroup from 'primevue/inputgroup'
import InputGroupAddon from 'primevue/inputgroupaddon'
import InputText from 'primevue/inputtext'
import InputNumber from 'primevue/inputnumber'
import InputMask from 'primevue/inputmask'
import RadioButton from 'primevue/radiobutton'
import Calendar from 'primevue/calendar'
import Dropdown from 'primevue/dropdown'
import Checkbox from 'primevue/checkbox'
import MultiSelect from 'primevue/multiselect'
import Button from 'primevue/button'
import ReadOnlyInput from './built-in/ReadOnlyInput.vue'
import Tags from './Tags.vue'

import { IChoice, IGroupChoice, InputBoxType, LabelCaseType } from '@/types'
import { DEFAULT_DATE_PRIMEVUE_FORMAT, DEFAULT_LIMIT_CHOICES } from '@/defaults'
import { convertToAPATitleCase } from '@/utils/string'

const TYPES = {
  INPUT_TEXT: ['floatLabel'],
  DROPDOWN: ['floatLabelDropdown', 'dropdown'],
}

const props = defineProps({
  modelValue: { required: true },
  default: { default: undefined },
  type: { type: String as PropType<InputBoxType>, default: 'text' },
  id: { type: String, required: true },
  label: { type: String, default: undefined },
  placeholder: { type: String, default: undefined },
  helpText: { type: String, default: undefined },
  required: { type: Boolean, default: false },
  readOnly: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false },
  isI18n: { type: Boolean, default: false },
  maxLength: { type: Number, default: undefined },
  invalid: { type: Boolean, default: false },
  errorMessage: { type: String, default: '' },
  badge: { type: String, default: undefined },
  badgeTooltip: { type: String, default: '' },
  caseConverter: { type: String as PropType<LabelCaseType>, default: undefined },
  // Addon
  prefixAddon: { type: String, default: undefined },
  suffixAddon: { type: String, default: undefined },
  // Dropdown
  showFilter: { type: Boolean, default: false },
  showClear: { type: Boolean, default: undefined },
  // Dropdown & Radio & Checkbox
  options: {
    type: Array as PropType<IChoice[] | undefined>,
    default: DEFAULT_LIMIT_CHOICES,
  },
  optionGroupLabel: { type: String, default: 'groupLabel' },
  optionGroupChildren: { type: String, default: 'items' },
  groupOptions: {
    type: Array as PropType<IGroupChoice[] | undefined>,
    default: undefined,
  },
  selectionLimit: { type: Number, default: undefined },
  // Calendar
  lqPresent: { type: Boolean, default: false },
  // Mask
  mask: { type: String, default: undefined },
  // Tags
  tags: { type: Array as PropType<string[]>, default: [] },
  allowEmpty: { type: Boolean, default: true },
})
const emit = defineEmits([
  'update:modelValue',
  'update:invalid',
  'update:errorMessage',
  'onPressEnter',
  'onTagRemove',
  'blur',
])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useLocaleFormatter } from '@/composables/localeFormatter'
const { formatLocaleLabel } = useLocaleFormatter()

const data = computed<any>({
  get() {
    if (![undefined, null, 0, ''].includes(props.modelValue as any)) return props.modelValue
    if (props.readOnly) return '—'
    return props.default
  },
  set(val: any) {
    emit('update:modelValue', val)
    if (!props.invalid) return
    emit('update:invalid', false)
    emit('update:errorMessage', '')
  },
})

// Filter group options
const filteredGroupOptions = computed(() => {
  if (props.groupOptions) {
    return props.groupOptions?.filter((group) => group.items.length)
  } else {
    return props.options
  }
})

// Check should show clear button
const showClear = computed(() => {
  if (props.showClear === false) return false
  if (!props.readOnly || !props.disabled) return props.showClear || !props.required
})

// Listen to 'ENTER' keypress and emit to parent
onMounted(() => {
  const element = document.getElementById(props.id)
  if (!element || !TYPES.INPUT_TEXT.includes(props.type)) return
  const onKeydown = (e: KeyboardEvent) => e.key === 'Enter' && emit('onPressEnter')
  element.addEventListener('keydown', onKeydown)
})

// Format options if label need i18n
function formatI18nOptions(options: IChoice[] | undefined) {
  if (!options) return options
  if (!props.isI18n) return options
  return options.map((option) => ({
    value: option.value,
    label: formatLocaleLabel(option.label),
  }))
}

// Password --------------------------------------

const showPassword = ref(false)

// -----------------------------------------------

// Choices ---------------------------------------

function getSuperscriptNumber(option: IChoice) {
  if (!props.options) return
  const superscriptedOptions = props.options.filter((option) => option.superscript)
  return superscriptedOptions.indexOf(option) + 1
}

// -----------------------------------------------

// Handle Convert Case ---------------------------

function handleConvertCase() {
  if (!props.caseConverter) return
  switch (props.caseConverter) {
    case 'apa':
      data.value = convertToAPATitleCase(data.value)
      break
    default:
      return
  }
}

// -----------------------------------------------
</script>
