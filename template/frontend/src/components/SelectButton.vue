<template>
  <SelectButton
    v-model="selected"
    :options="options"
    optionLabel="title"
    optionValue="value"
    :unselectable="false"
  >
    <template #option="slotProps">
      {{ t(slotProps.option.title) }}
    </template>
  </SelectButton>
</template>
<script lang="ts" setup>
import { PropType, ref, watch } from 'vue'
import SelectButton from 'primevue/selectbutton'
import { ISelectButtonOption } from '@/types'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const props = defineProps({
  modelValue: { type: String, required: true },
  options: { type: Array as PropType<ISelectButtonOption[]>, required: true, default: [] },
  selectOption: { type: String }
})
const emit = defineEmits(['update:modelValue'])

const selected = ref(props.selectOption?props.selectOption:props.modelValue)
watch(selected, (value) => emit('update:modelValue', value))
watch(
  () => props.modelValue,
  (value) => (selected.value = props.selectOption?props.selectOption:value)
)
</script>
