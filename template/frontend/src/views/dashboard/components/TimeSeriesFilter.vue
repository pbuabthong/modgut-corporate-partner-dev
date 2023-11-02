<template>
  <div>
    <InputBox
      id="package-filter"
      v-model="selectedPackageValue"
      :label="t('title.filterByPackage')"
      type="dropdown"
      class="tw-font-medium tw-mb-6"
    />
    <InputBox
      id="affiliate-filter"
      v-model="selectedAffiliateValues"
      :label="t('title.filterByAffiliate')"
      type="checkbox"
      :options="createChoices(affiliates)"
    />
    <button
      @click="selectedAffiliateValues = []"
      type="button"
      :disabled="!selectedAffiliateValues.length"
      class="c-btn-slate-light tw-w-full px-3 py-2 tw-rounded-full tw-mt-3"
    >
      {{ t('common.clearFilter') }}
    </button>
  </div>
</template>
<script lang="ts" setup>
import InputBox from '@/components/InputBox.vue'
import { PropType, computed } from 'vue'

import { createChoices } from '@/utils/form'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const props = defineProps({
  affiliates: { type: Array as PropType<string[]>, required: true },
  selectedAffiliates: { type: Array as PropType<string[]>, required: true },
  selectedPackage: { type: String, required: true },
})
const emit = defineEmits(['update:selectedAffiliates', 'update:selectedPackage'])

const selectedAffiliateValues = computed({
  get: () => props.selectedAffiliates,
  set: (value) => emit('update:selectedAffiliates', value),
})

const selectedPackageValue = computed({
  get: () => props.selectedPackage,
  set: (value) => emit('update:selectedPackage', value),
})
</script>
