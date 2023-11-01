<template>
  <div>
    <Container :title="t('title.questionnaire')" bordered>
      <template #default>
        <ProgressBar :value="completePercentage" />
        <div class="tw-grid tw-grid-cols-3 tw-gap-6">
          <div class="tw-col-span-2">
            <div
              v-for="(question, key) in questionsInPage"
              :class="{'tw-bg-slate-100 tw-opacity-30 tw-rounded-lg tw-py-3 tw-cursor-not-allowed': isDisabledQuestion(key as string)}"
              class="tw-px-3 tw-my-3"
            >
              <InputBox
                v-if="question.type === 'tags'"
                v-model="tempInput"
                type="tags"
                :id="(key as string)"
                :label="formatQuestion(question.question, key as string)"
                :required="isRequired(question, key as string)"
                :tags="question.answer as string[] || []"
                @onPressEnter="handlePressEnter"
                @onTagRemove="handleTagRemove"
                :disabled="isDisabledQuestion(key as string)"
                class="tw-mb-6"
              />
              <InputBox
                v-else
                v-model="question.answer"
                :type="question.type"
                :id="(key as string)"
                :label="formatQuestion(question.question, key as string)"
                :options="localizeChoices(question.choices)"
                :required="isRequired(question, key as string)"
                :disabled="isDisabledQuestion(key as string)"
                class="tw-mb-6"
              />
              <div
                v-if="showDescription(key as string)"
                :class="{
                  'tw-text-slate-500': question.descriptionType === 'info',
                  'tw-text-rose-500 tw-border-rose-500': question.descriptionType === 'warning',
                }"
                class="tw-border-l-2 tw-pl-6 tw-py-2 tw-mb-6 tw-italic"
              >
                {{ t('template', { th: question.description?.th, en: question.description?.en }) }}
              </div>
            </div>
          </div>
          <div>
            <div class="tw-border tw-rounded-lg tw-py-6">
              <VerticalTimeline
                :events="timeline.processes"
                :passedIndexes="completedPageIndexes"
                :currentIndex="timeline.currentIndex"
              />
            </div>
          </div>
        </div>
        <div class="tw-flex tw-justify-between">
          <Button
            id="previous-qtn-page"
            :label="t('common.previous')"
            icon="fa-solid fa-chevron-left"
            @click="router.push({ query: { ...route.query, page: neighbor.prev } })"
            :disabled="neighbor.prev === null"
            buttonType="leftSlash"
            class="c-btn-slate"
          ></Button>
          <Button
            id="next-qtn-page"
            :label="
              page === questionnaires.length - 1
                ? t('action.submitQuestionnaire')
                : t('common.next')
            "
            :icon="
              page === questionnaires.length - 1 ? 'fa-solid fa-check' : 'fa-solid fa-chevron-right'
            "
            @click="handleNextPage"
            :disabled="!isCompletelyFilled"
            buttonType="rightSlash"
            class="c-btn-pri"
          ></Button>
        </div>
      </template>
    </Container>
    <Dialog
      v-model:visible="confirming"
      @confirm="submit"
      type="warning"
      :yesLabel="t('common.submit')"
      :noLabel="t('common.cancel')"
    >
      <div class="tw-text-center">
        <div class="tw-text-lg tw-font-medium tw-mb-3">
          {{ t('instruction.confirmSubmitQuestionnaire[0]') }}
        </div>
        <div>{{ t('instruction.confirmSubmitQuestionnaire[1]') }}</div>
      </div>
    </Dialog>
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed, ref, watch } from 'vue'

import VerticalTimeline from '@/components/VerticalTimeline.vue'
import Container from '@/components/Container.vue'
import ProgressBar from '@/components/ProgressBar.vue'
import InputBox from '@/components/InputBox.vue'
import Button from '@/components/Button.vue'
import Dialog from '@/components/Dialog.vue'

import { IQuestionnaire, IQuestion, ICustomerProfile } from '@/types/data'

const props = defineProps({
  customer: { type: Object as PropType<ICustomerProfile>, required: true },
})

import { useI18n } from 'vue-i18n'
const { t, locale } = useI18n()

import { useRoute, useRouter } from 'vue-router'
const route = useRoute()
const router = useRouter()

// Questionnaire Page --------------------------

import { questionnaireTemplate } from '../configs/questionnaire'

const questionnaires = ref<IQuestionnaire[]>(questionnaireTemplate)
const confirming = ref<boolean>(false)

if (!route.query.page) router.replace({ query: { ...route.query, page: 1 } })

const page = computed(() => parseInt(route.query.page as string) - 1)
const neighbor = computed(() => {
  let prev: number | null = page.value
  let next: number | null = page.value + 2
  if (prev < 1) prev = null
  if (next > questionnaires.value.length) next = null
  return { prev, next }
})

const questionsInPage = computed(() => {
  return questionnaires.value[page.value]
})

function handleNextPage() {
  // If last page, open confirmation modal, otherwise, go to next page
  if (page.value === questionnaires.value.length - 1) return (confirming.value = true)
  router.push({ query: { ...route.query, page: neighbor.value.next } })
}

// Scroll to top when page changes
watch(page, () => scrollToTop())

// ---------------------------------------------

// Timeline ------------------------------------

const timeline = computed(() => {
  return { processes: qtnProcesses.value, currentIndex: parseInt(route.query.page as string) - 1 }
})

const completedPageIndexes = ref<number[]>([])

watch(page, () => {
  completedPageIndexes.value = []
  questionnaires.value.forEach((_, index) => {
    if (checkCompletelyFilled(index)) completedPageIndexes.value.push(index)
  })
})

// ---------------------------------------------

// Form ----------------------------------------

const isCompletelyFilled = computed(() => checkCompletelyFilled())

function checkCompletelyFilled(index: number | undefined = undefined) {
  const questions = questionnaires.value[index || index === 0 ? index : page.value]
  for (const key in questions) {
    const question = questions[key]
    // If question is required and not filled (text: using `answer` property, choice: using `length` property)
    if (isRequired(question, key) && (!question.answer || !question.answer?.length)) return false
  }
  return true
}

const completePercentage = computed(() => {
  // Get list of questions
  const listOfQuestions: { [key: string]: any } = {}
  questionnaires.value.forEach((page) => {
    for (const [key, q] of Object.entries(page)) {
      listOfQuestions[key] = q
    }
  })
  // Get total number of questions (without disabled questions and not required questions)
  const numberOfQuestions = Object.entries(listOfQuestions).filter(
    ([key, q]) => !isDisabledQuestion(key) && isRequired(q, key)
  ).length
  // Get number of filled questions
  const numberOfFilledQuestions = Object.entries(listOfQuestions).filter(
    ([key, q]) => !isDisabledQuestion(key) && isRequired(q, key) && (q.answer || q.answer?.length)
  ).length
  // Calculate percentage
  return Math.round((numberOfFilledQuestions / numberOfQuestions) * 100)
})

// TODO: Submit questionnaire
function submit() {}

// ---------------------------------------------

// Config --------------------------------------

import { qtnProcesses } from '../configs/qtnConfig'
import { IChoice, ILocaleChoice, ILocaleLabel } from '@/types'
import { scrollToTop } from '@/utils/screen'

function formatQuestion(question: ILocaleLabel, key: string) {
  const questionNumber = key.substring(1, key.length).replace('_', '.')
  return `${questionNumber}. ${t('template', { th: question.th, en: question.en })}`
}

// ---------------------------------------------

// Choices -------------------------------------

function localizeChoices(choices: ILocaleChoice[]) {
  return choices.map((choice) => ({
    label: t('template', { th: choice.label.th, en: choice.label.en }),
    value: choice.value,
    superscript: locale.value === 'en' ? choice.superscript : undefined,
  })) as IChoice[]
}

// ---------------------------------------------

// Tags Input ----------------------------------

const tempInput = ref<string>('')

function handlePressEnter(e: KeyboardEvent) {
  const elem = e.target as HTMLInputElement
  const question = questionnaires.value[page.value][elem.id] as IQuestion
  const tags = question.answer as string[]
  if (tempInput.value && !tags.includes(tempInput.value)) tags.push(tempInput.value)
  tempInput.value = ''
}

function handleTagRemove(_: string, index: number, id: string) {
  const question = questionnaires.value[page.value][id] as IQuestion
  if (!question.answer) return
  ;(question.answer as string[]).splice(index, 1)
}

// ---------------------------------------------

// Condition -----------------------------------

function isDisabledQuestion(key: string) {
  const q1_8 = questionnaires.value[0].q1_8
  switch (key) {
    // Disable `q1_9` if `q1_8` not has `Other` as its answer
    case 'q1_9':
      const comparator = q1_8.choices[q1_8.choices.length - 1].value
      return !q1_8.answer?.includes(comparator)
    // Disable `q1_10` if `q1_8` not has answer
    case 'q1_10':
      return !q1_8.answer?.length
    // Disable `q3_3` if customer is male
    case 'q3_3':
      return props.customer.gender === 'male'
    default:
      return false
  }
}

function isRequired(question: IQuestion, key: string) {
  switch (key) {
    case 'q1_9':
    case 'q1_10':
      return !isDisabledQuestion(key)
    default:
      return question.required
  }
}

function showDescription(key: string) {
  switch (key) {
    case 'q1_1':
      return locale.value === 'en'
    case 'q3_7':
      return questionnaires.value[2].q3_7.answer === 'ภายใน 1 เดือนที่ผ่านมา'
  }
}

// ---------------------------------------------

// Auto-fill -----------------------------------

// Auto-fill `q3_3` if customer gender is `male`
watch(props.customer, (customer) => {
  const q3_3 = questionnaires.value[2].q3_3
  if (customer.gender === 'male') q3_3.answer = 'ไม่ใช่'
})

// Auto reset `q1_9` if `q1_8` not has `Other` as its answer
// Auto reset `q1_10` if `q1_8` not has answer
watch(questionnaires.value[0].q1_8, (q1_8) => {
  // q1_9
  const q1_9 = questionnaires.value[0].q1_9
  const comparator = q1_8.choices[q1_8.choices.length - 1].value
  if (!q1_8.answer?.includes(comparator)) q1_9.answer = []
  // q1_10
  const q1_10 = questionnaires.value[0].q1_10
  if (!q1_8.answer?.length) q1_10.answer = ''
})

// ---------------------------------------------
</script>
