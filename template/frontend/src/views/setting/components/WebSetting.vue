<template>
  <PartnerInfo :partnerInfo="partnerInfo" :logoFile="logoFile" />
  <Container bordered v-for="item in config" :title="t(item.title)" :type="item.containerType">
    <ul class="tw-list-decimal sm:tw-ml-5">
      <template v-for="(question, questionKey) in item.questions">
        {{ questionKey }} {{ question.choices }}
        <div class="sm:tw-pl-5 tw-pb-5">
          <li class="tw-mt-8 tw-mb-2">
            <label>{{ t(question.label) }}</label>
            <div v-if="typeof question.subLabel === 'string'" class="tw-text-slate-500 tw-mb-3">
              <label>{{ t(question.subLabel) }}</label>
            </div>
          </li>
          <div
            v-for="choice of (question.choices as IChoice[])"
            class="tw-items-center tw-ml-5 tw-mr-10 tw-gap-5 tw-flex tw-mb-2"
          >
            <RadioButton
              v-model="partnerInfo[questionKey as keyof IPartner]"
              :name="choice.label"
              :value="choice.value"
              disabled
            />
            <label :for="choice.label" class="tw-mb-0 sm:tw-ml-2">{{ t(choice.label) }}</label>
          </div>
          <ul class="tw-list-decimal">
            <div
              v-for="(subQuestion, subQuestionKey) in question.subQuestions"
              class="tw-mt-5 tw-ml-5"
            >
              <li class="tw-mb-2">
                <label>{{ t(subQuestion.label) }}</label>
              </li>
              <div
                v-for="choice of (subQuestion.choices as IChoice[])"
                class="tw-flex tw-items-center tw-gap-5 sm:tw-ml-5 tw-mb-2"
              >
                <RadioButton :name="choice.label" :value="choice.value" disabled />
                <label :for="choice.label" class="tw-mb-0 sm:tw-ml-2 tw-flex tw-flex-row">
                  {{ t(choice.label) }}
                </label>
              </div>
            </div>
          </ul>
        </div>
      </template>
    </ul>
  </Container>
</template>
<script setup lang="ts">
import { onMounted, ref } from 'vue'

import RadioButton from 'primevue/radiobutton'
import Container from '@/components/Container.vue'
import PartnerInfo from './PartnerInfo.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { webConfig } from '../configs/webConfig.ts'
import { IPartner } from '@/types/data'
const config = ref(webConfig)

// Partner Config Data -----------------------------------

import { usePartner } from '@/composables/partner'
import { IChoice } from '@/types'
const { partnerInfo } = usePartner()

// -------------------------------------------------------

// Logo --------------------------------------------------

const logoFile = ref<File>()

onMounted(async () => {
  const logo = await fetch('/images/logo-partner.webp')
  logoFile.value = new File([await logo.blob()], 'logo-partner.webp')
})

// -------------------------------------------------------
</script>
