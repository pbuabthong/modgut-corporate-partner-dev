<template>
  <div>
    <Container :title="t('title.healthInfo')" type="2Columns" bordered>
      <template #left>
        <div class="tw-mb-6">
          <label class="tw-font-medium">{{ t('title.healthUnderlyingDiseases') }}</label>
          <div class="tw-flex tw-items-center tw-gap-6">
            <div>
              <RadioButton inputId="disease-true" name="disease" value="true" disabled />
              <label for="disease-true" class="tw-mb-0 tw-ml-2">{{ t('common.have') }}</label>
            </div>
            <div>
              <RadioButton inputId="disease-false" name="disease" value="false" disabled />
              <label for="disease-false" class="tw-mb-0 tw-ml-2">{{ t('common.notHave') }}</label>
            </div>
          </div>
        </div>
        <div v-for="(en, th) in health.underlyingDiseases" class="tw-mb-2">
          <Checkbox :id="en" disabled />
          <label :for="en" class="tw-mb-0 tw-ml-3 tw-capitalize">{{
            t('template', { en, th })
          }}</label>
        </div>
        <div class="tw-mt-6">
          <label for="">{{ t('common.other') }}</label>
          <div class="tw-border tw-rounded-lg tw-p-3">
            <Badges :texts="otherList.underlyingDiseases" />
          </div>
        </div>
      </template>
      <template #right>
        <div class="tw-mb-6">
          <label class="tw-font-medium">{{ t('title.healthAbnormalities') }}</label>
          <div class="tw-flex tw-items-center tw-gap-6">
            <div>
              <RadioButton inputId="abnormal-true" name="abnormal" value="true" disabled />
              <label for="abnormal-true" class="tw-mb-0 tw-ml-2">{{ t('common.have') }}</label>
            </div>
            <div>
              <RadioButton inputId="abnormal-false" name="abnormal" value="false" disabled />
              <label for="abnormal-false" class="tw-mb-0 tw-ml-2">{{ t('common.notHave') }}</label>
            </div>
          </div>
        </div>
        <div v-for="(en, th) in health.abnormalities" class="tw-mb-2">
          <Checkbox :id="en" disabled />
          <label :for="en" class="tw-mb-0 tw-ml-3 tw-capitalize">{{
            t('template', { en, th })
          }}</label>
        </div>
        <div class="tw-mt-6">
          <label for="">{{ t('common.other') }}</label>
          <div class="tw-border tw-rounded-lg tw-p-3">
            <Badges :texts="otherList.abnormalities" />
          </div>
        </div>
      </template>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'

import Checkbox from 'primevue/checkbox'
import RadioButton from 'primevue/radiobutton'
import Container from '@/components/Container.vue'
import Badges from '@/components/Badges.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Health data
import health from '../configs/health.json'
import { ICustomerHealth } from '@/types/data'
const haveList = ref<ICustomerHealth>({ underlyingDiseases: [], abnormalities: [] })
const otherList = ref<ICustomerHealth>({ underlyingDiseases: [], abnormalities: [] })

// TODO: Getting data from API
otherList.value.underlyingDiseases = ['diabetes', 'hypertension']
otherList.value.abnormalities = ['asthma', 'allergy']
</script>
