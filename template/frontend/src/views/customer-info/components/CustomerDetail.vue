<template>
  <div>
    <Container :title="t('title.customerInfo')" bordered>
      <template #headerRight>
        <slot name="headerRight"></slot>
      </template>
      <div class="tw-grid tw-grid-cols-12 tw-gap-3">
        <template v-for="(field, key) in form" :key="locale">
          <div v-if="key === 'nationality'" :class="field.span" class="tw-my-3">
            <label>{{ t(field.label) }}</label>
            <div class="tw-flex tw-items-center tw-gap-6">
              <div>
                <RadioButton
                  v-model="formData[field.dataKey]"
                  inputId="nation-thai"
                  name="nation"
                  value="thai"
                  :disabled="!editable || field.disabled"
                />
                <label for="nation-thai" class="tw-mb-0 tw-ml-2">{{ t('common.thai') }}</label>
              </div>
              <div>
                <RadioButton
                  v-model="formData[field.dataKey]"
                  inputId="nation-other"
                  name="nation"
                  value="other"
                  :disabled="!editable || field.disabled"
                />
                <label for="nation-other" class="tw-mb-0 tw-ml-2">{{ t('common.other') }}</label>
              </div>
            </div>
          </div>
          <InputBox
            v-else
            v-model="formData[field.dataKey]"
            :id="key"
            :label="t(field.label)"
            :type="field.type"
            :options="formatI18nOptions(field.options)"
            :lqPresent="field.lqPresent"
            :mask="field.mask"
            :disabled="!editable || field.disabled"
            :class="field.span"
          />
        </template>
      </div>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { reactive, ref, watch } from 'vue'
import RadioButton from 'primevue/radiobutton'
import Container from '@/components/Container.vue'

import { ICustomerProfile } from '@/types/data'

defineProps({
  // TODO data: { type: Object as PropType<ICustomerProfile>, required: true },
  editable: { type: Boolean, default: false },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { CUSTOMER_PROFILE_FORM_INITIATE_STATE } from '@/assets/default'
const formData = reactive<ICustomerProfile>(CUSTOMER_PROFILE_FORM_INITIATE_STATE)

// Auto calculation
// BMI
import { getBMI } from '@/utilities/profile'
watch([() => formData.weight, () => formData.height], () => {
  console.log(formData)
  if (!formData.weight || !formData.height) return
  formData.bmi = getBMI(formData.weight, formData.height)
})

// Format options if label need i18n
import { IDropdownOption } from '@/types'
function formatI18nOptions(options: IDropdownOption[] | undefined) {
  if (!options) return options
  return options.map((option) => ({
    value: option.value,
    label: t(option.label),
  }))
}

// Form Config
import { config } from '../configs/customerConfig'
const form = ref(config)
</script>
