<template>
  <div>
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
            class="p-outline-none tw-border-0 tw-w-full tw-p-0 tw-pl-3"
          />
          <label :for="id" class="tw-leading-6">
            {{ placeholder }}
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
          :modelValue="dropdownFormattedData"
          @update:modelValue="handleDropdownValueChange"
          :options="options"
          optionLabel="label"
          class="tw-w-full -tw-mt-2 p-padding-none p-outline-none p-trigger-right tw-border-none"
        />
      </div>
    </template>
    <template v-else-if="type === 'dropdown'">
      <label>
        {{ label }}
        <span v-if="required" class="tw-text-rose-500">*</span>
      </label>
      <Dropdown
        :modelValue="dropdownFormattedData"
        @update:modelValue="handleDropdownValueChange"
        :options="options"
        optionLabel="label"
        :filter="showFilter"
        class="tw-w-full"
      />
    </template>
    <template v-else>
      <label :for="id">
        {{ label }}
        <span v-if="required" class="tw-text-rose-500">*</span>
      </label>
      <InputText :id="id" type="text" v-model="data" class="tw-w-full" :disabled="disabled" />
    </template>
    <div v-if="helpText" class="tw-text-slate-500 tw-text-xs tw-mt-3 tw-italic">
      * {{ helpText }}
    </div>
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed, onMounted, ref, watch } from 'vue'
import InputText from 'primevue/inputtext'
import Dropdown from 'primevue/dropdown'

import { IDropdownOption, InputBoxType } from '@/types'
import { DEFAULT_LIMIT_OPTIONS } from '@/assets/default'

const TYPES = {
  INPUT_TEXT: ['floatLabel'],
  DROPDOWN: ['floatLabelDropdown', 'dropdown'],
}

const props = defineProps({
  modelValue: { required: true, default: undefined },
  default: { default: undefined },
  type: { type: String as PropType<InputBoxType>, default: 'default' },
  id: { type: String, required: true },
  label: { type: String, default: undefined },
  placeholder: { type: String, default: undefined },
  helpText: { type: String, default: undefined },
  required: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false },
  // Dropdown options
  showFilter: { type: Boolean, default: false },
  options: {
    type: Array as PropType<IDropdownOption[] | undefined>,
    default: DEFAULT_LIMIT_OPTIONS,
  },
})
const emit = defineEmits(['update:modelValue', 'onPressEnter'])

const data = ref(null as any)

// Initial data with modelValue or default
data.value = props.modelValue || props.default

// Watch data change
watch(
  () => props.modelValue,
  (val) => (data.value = val)
)
watch(data, (val) => emit('update:modelValue', val))

// Get Dropdown option from modelValue
const dropdownFormattedData = computed(() => {
  const EMPTY = { label: '', value: '' }
  if (!props.options) return EMPTY
  return props.options.find((option) => option.value === props.modelValue) || EMPTY
})

// Handle Dropdown change, update data
function handleDropdownValueChange(modelValue: IDropdownOption) {
  data.value = modelValue.value
}

// Listen to 'ENTER' keypress and emit to parent
onMounted(() => {
  const element = document.getElementById(props.id)
  if (!element || !TYPES.INPUT_TEXT.includes(props.type)) return
  const onKeydown = (e: KeyboardEvent) => e.key === 'Enter' && emit('onPressEnter')
  element.addEventListener('keydown', onKeydown)
})
</script>
