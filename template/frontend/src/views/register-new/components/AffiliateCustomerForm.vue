<template>
  <div>
    <Container
      :title="t(isMinorProfile ? 'title.minorAffiliates' : 'title.customerAffiliates')"
      bordered
    >
      <div class="tw-grid tw-grid-cols-12 tw-gap-3">
        <InputBox
          v-model="formData.hn"
          id="hn"
          :label="t('title.hn')"
          type="text"
          :helpText="t('instruction.hnLength')"
          v-model:invalid="validationState.hn.state"
          v-model:errorMessage="validationState.hn.message"
          :disabled="!editable"
          :readOnly="!editable"
          @blur="emit('inputBlur', 'hn')"
          required
          class="tw-col-span-12"
        />
        <InputBox
          :modelValue="t('template', { th: affiliate.name_th, en: affiliate.name_en })"
          id="affiliate-name"
          :label="t('title.affiliate')"
          type="text"
          readOnly
          disabled
          class="tw-col-span-6"
        />
        <InputBox
          :modelValue="affiliate.location"
          id="affiliate-location"
          :label="t('title.affiliateLocation')"
          type="text"
          readOnly
          disabled
          class="tw-col-span-6"
        />
      </div>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed, ref, watch } from 'vue'
import { ValidationError } from 'joi'

import Container from '@/components/Container.vue'
import InputBox from '@/components/InputBox.vue'

import { IAffiliate, ICustomerProfile } from '@/types/data'
import { CUSTOMER_PROFILE_FORM_INIT_STATE } from '@/defaults'

import { useRoute } from 'vue-router'
const route = useRoute()

const props = defineProps({
  data: { type: Object as PropType<ICustomerProfile>, required: true },
  affiliate: { type: Object as PropType<IAffiliate>, required: true },
  validationError: { type: Object as PropType<ValidationError> },
  editable: { type: Boolean, default: true },
})
const emit = defineEmits(['update:data', 'inputBlur'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Customer Data ----------------------------------------------------------

// check type of customer
const isMinorProfile = computed(() => route.name === 'registerNewMinor' || props.data.parent_id)

// Set initial data & update on props change
const formData = computed({
  get() {
    return props.data || JSON.parse(JSON.stringify(CUSTOMER_PROFILE_FORM_INIT_STATE))
  },
  set(value) {
    emit('update:data', value)
  },
})

// ----------------------------------------------------------------------

// Validation -----------------------------------------------------------

import { getInvalidKeys, setFormValidationStates } from '@/utils/form'
import { IFormValidationState } from '@/types/form'

const dataKeys = ['hn']
const validationState = ref<IFormValidationState>(setFormValidationStates(dataKeys))

watch(
  () => props.validationError,
  (ve: ValidationError | undefined) => {
    if (!ve) return
    const invalidKeys = getInvalidKeys(ve)
    invalidKeys.forEach((k) => {
      if (!validationState.value[k as string]) return
      validationState.value[k as string].state = true
      const message = ve.details.find((d) => d.context?.label === k)?.message
      validationState.value[k as string].message = message as string
    })
  }
)

// ----------------------------------------------------------------------
</script>
