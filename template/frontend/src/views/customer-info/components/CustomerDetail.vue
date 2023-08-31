<template>
  <div>
    <Container :title="t('title.customerInfo')" bordered>
      <template #headerRight>
        <slot name="headerRight"></slot>
      </template>
      <div class="tw-grid tw-grid-cols-12 tw-gap-3">
        <template v-for="(field, key) in form">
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
            :options="field.options"
            :showFilter="field.showFilter"
            :isI18n="field.isI18n"
            :lqPresent="field.lqPresent"
            :mask="field.mask"
            :required="field.required"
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

import { ICustomerProfile, NameTitle } from '@/types/data'

defineProps({
  // TODO data: { type: Object as PropType<ICustomerProfile>, required: true },
  editable: { type: Boolean, default: false },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { CUSTOMER_PROFILE_FORM_INITIATE_STATE } from '@/assets/default'
const formData = reactive<ICustomerProfile>(CUSTOMER_PROFILE_FORM_INITIATE_STATE)

// Auto calculation
import { getBMI, getGender } from '@/utils/profile'
// [BMI] from weight and height
watch([() => formData.weight, () => formData.height], () => {
  if (!formData.weight || !formData.height) return
  formData.bmi = getBMI(formData.weight, formData.height)
})
// [Gender] from title
watch(
  () => formData.title,
  () => {
    if (!formData.title) return
    formData.gender = getGender(formData.title as NameTitle)
  }
)

// Form Config
import { config } from '../configs/customerConfig'
const form = ref(config)
</script>
