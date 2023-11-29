<template>
  <Container bordered v-for="item in config" :title="t(item.title)" :type="item.containerType">
    <template v-if="item.logoUpload === true" #left>
      <PartnerNameCard :name="partnerInfo.name" :logo="logoFile" disabled />
    </template>
    <template #right>
      <div class="tw-grid tw-grid-cols-12 tw-gap-3 sm:tw-mt-auto tw-mt-10">
        <div v-for="input in item.inputBox" :class="input.span">
          <InputBox
            :modelValue="partnerInfo[input.dataKey as keyof IPartner]"
            :id="input.id"
            :label="t(input.label)"
            :type="input.type"
            :required="input.required"
            :options="input.options"
            :showFilter="input.showFilter"
            :suffixAddon="input.suffixAddon"
            :helpText="input.helpText && t(input.helpText)"
            readOnly
            disabled
            class="tw-mb-3"
          />
        </div>
      </div>
    </template>
    <ul class="tw-list-decimal sm:tw-ml-5">
      <template v-for="question in item.questions">
        <div class="sm:tw-pl-5 tw-pb-5">
          <li class="tw-mt-8 tw-mb-2">
            <label>{{ t(question.label) }}</label>
            <div v-if="typeof question.subLabel === 'string'" class="tw-text-slate-500 tw-mb-3">
              <label>{{ t(question.subLabel) }}</label>
            </div>
          </li>
          <div
            v-for="choice of question.choices"
            class="tw-items-center tw-ml-5 tw-mr-10 tw-gap-5 tw-flex tw-mb-2"
          >
            <RadioButton :name="choice" :value="choice" />
            <label :for="choice" class="tw-mb-0 sm:tw-ml-2">{{ t(choice) }}</label>
          </div>
          <ul class="tw-list-decimal">
            <div v-for="subQuestion in question.subQuestions" class="tw-mt-5 tw-ml-5">
              <li class="tw-mb-2">
                <label>{{ t(subQuestion.label) }}</label>
              </li>
              <div
                v-for="choice of subQuestion.choices"
                class="tw-flex tw-items-center tw-gap-5 sm:tw-ml-5 tw-mb-2"
              >
                <RadioButton :name="choice" :value="choice" />
                <label :for="choice" class="tw-mb-0 sm:tw-ml-2 tw-flex tw-flex-row">{{
                  t(choice)
                }}</label>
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
import InputBox from '@/components/InputBox.vue'
// import LogoUpload from './LogoUpload.vue'
// import MainPartnerNameCard from './MainPartnerNameCard.vue'
import PartnerNameCard from './PartnerNameCard.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { webConfig } from '../configs/webConfig.ts'
import { IPartner } from '@/types/data'
const config = ref(webConfig)

// Partner Config Data -----------------------------------

import { usePartner } from '@/composables/partner'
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
