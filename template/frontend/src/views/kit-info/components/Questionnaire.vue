<template>
    <div>
        <Container :title="t('title.questionnaire')" bordered>
      <template #default>
        <div class="tw-mb-12 tw-pt-3 sm:tw-mx-12">
          <VerticalTimeline :events="timeline.processes" :currentIndex="timeline.currentIndex" />
        </div>
        <ProgressBar :value="50"/>
        <div v-for="(each_question) in qtnSrc['page1']">
          <div v-if="each_question.question_type == 'radio_button'">
            <RadioButtonForm :data="(each_question)"/>
          </div>
          <div v-else-if="each_question.question_type == 'checkbox'">
            <div class="tw-mt-5"> {{ each_question.question }}</div>
            <div v-for="(choice) in each_question.choices">
                <Checkbox
                v-model="each_question.answer"
                :value="choice.value"
                name="underlyingDiseases"
                :disabled="false"
                class="tw-mt-1"
              />
                <label for="q" class="tw-mb-0 tw-ml-2">{{ choice.label }}</label>
            </div>
          </div>
          
          <div v-else>
            <div class="tw-mt-5"> {{ each_question.question }}</div>
            <!-- tags-input -->

          </div>
        </div>
        
      </template>
    </Container>
        
    </div>
</template>
<script lang="ts" setup>
import VerticalTimeline from '@/components/VerticalTimeline.vue'
import {  computed } from 'vue'
// import RadioButton from 'primevue/radiobutton'
import Checkbox from 'primevue/checkbox'
import Container from '@/components/Container.vue'
import ProgressBar from '@/components/ProgressBar.vue'
import { useI18n } from 'vue-i18n'
import qtnSrc from '@/mocks/questionnaireTH.json'
import RadioButtonForm from './RadioButtonForm.vue'
const { t } = useI18n()


// const data = ref<IQuestionnaire>[](qtnSrc['page1'])

import { qtnProcesses } from '../configs/qtnConfig'

// Timeline -------------------------------------------

const timeline = computed(() => {
  let currentIndex
    currentIndex = 0
  return { processes: qtnProcesses.value, currentIndex }
})

// ----------------------------------------------------
</script>
