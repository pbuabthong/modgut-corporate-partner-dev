<template>
  <div>
    <Container :title="t('title.questionnaire')" bordered>
      <template #headerRight>
        <div class="tw-flex tw-items-center tw-gap-2">
          <button
            v-if="!completed"
            @click="openPrintDialog"
            v-tooltip:left="t('action.printQtn')"
            class="c-btn-square c-btn-slate tw-rounded-full"
          >
            <i class="fa-solid fa-print"></i>
          </button>
          <InlineMessage v-if="completed" severity="success">
            {{ convertToAPATitleCase(t('success.completedQuestionnaire')) }}
          </InlineMessage>
        </div>
      </template>
      <template #default>
        <LoadingScreen v-if="isLoading" />
        <template v-else>
          <Message
            v-if="displayMessage.isShown"
            :severity="displayMessage.severity"
            :closable="false"
          >
            {{ displayMessage.message }}
          </Message>
          <ProgressBar :value="completePercentage" />
          <div class="tw-grid tw-grid-cols-1 xl:tw-grid-cols-3 tw-gap-6">
            <div class="xl:tw-order-last">
              <div class="tw-border tw-rounded-lg tw-py-6">
                <VerticalTimeline
                  :events="timeline.processes"
                  :passedEvents="completedPageState"
                  :currentIndex="timeline.currentIndex"
                />
              </div>
            </div>
            <div class="tw-col-span-2">
              <div
                v-for="(question, key) in questionsInPage"
                :class="{'tw-rounded-lg tw-py-3 tw-cursor-not-allowed': isDisabledQuestion(key as string), 'tw-bg-slate-100 tw-opacity-30': isDisabledQuestion(key as string) && !completed}"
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
                    'tw-text-rose-500 tw-border-rose-500': question.descriptionType === 'warn',
                  }"
                  class="tw-border-l-2 tw-pl-6 tw-py-2 tw-mb-6 tw-italic"
                >
                  {{
                    t('template', { th: question.description?.th, en: question.description?.en })
                  }}
                </div>
              </div>
            </div>
          </div>
          <div class="tw-flex tw-justify-between">
            <Button
              rounded
              id="previous-qtn-page"
              :label="t('common.previous')"
              icon="fa-solid fa-chevron-left"
              @click="handlePreviousPage"
              :disabled="neighbor.prev === null"
              buttonType="leftSlash"
              class="c-btn-slate"
            ></Button>
            <Button
              v-if="isShowNextButton"
              rounded
              id="next-qtn-page"
              :label="nextButtonState ? t('action.submitQuestionnaire') : t('common.next')"
              :icon="nextButtonState ? 'fa-solid fa-check' : 'fa-solid fa-chevron-right'"
              @click="handleNextPage"
              :disabled="!isCompletelyFilled || isSubmitLoading"
              :isLoading="isSubmitLoading"
              buttonType="rightSlash"
              class="c-btn-pri"
            ></Button>
          </div>
        </template>
      </template>
    </Container>
    <FinishQuestionnaireDialog
      v-model:confirming="confirming"
      @confirm="handleFinishQuestionnaire"
    />
    <SuccessQuestionnaireDialog v-model:success="success" @close="handleSuccessfulLeave" />
    <PrintQuestionnaireDialog ref="printQuestionnaireDialog" @confirm="print" />
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed, nextTick, ref, watch } from 'vue'

import Message from 'primevue/message'
import InlineMessage from 'primevue/inlinemessage'
import LoadingScreen from '@/components/built-in/LoadingScreen.vue'
import VerticalTimeline from '@/components/VerticalTimeline.vue'
import Container from '@/components/Container.vue'
import ProgressBar from '@/components/ProgressBar.vue'
import InputBox from '@/components/InputBox.vue'
import Button from '@/components/Button.vue'
import FinishQuestionnaireDialog from './FinishQuestionnaireDialog.vue'
import SuccessQuestionnaireDialog from './SuccessQuestionnaireDialog.vue'
import PrintQuestionnaireDialog from './PrintQuestionnaireDialog.vue'

import { IQuestion, ICustomerProfile } from '@/types/data'
import { CUSTOMER_PROFILE_FORM_INIT_STATE } from '@/defaults'
import { IChoice, ILocaleChoice, ILocaleLabel } from '@/types'
import { convertToAPATitleCase } from '@/utils/string'

defineOptions({ inheritAttrs: false })

const props = defineProps({
  customer: {
    type: Object as PropType<ICustomerProfile>,
    default: { ...CUSTOMER_PROFILE_FORM_INIT_STATE },
    required: true,
  },
  hashCode: { type: String, required: true },
})

import { useI18n } from 'vue-i18n'
const { t, locale } = useI18n()

import { useRoute, useRouter } from 'vue-router'
const route = useRoute()
const router = useRouter()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

// ---------------------------------------------

// Paper-based Questionniare -------------------

import axios, { AxiosError } from 'axios'
import { getCSRFConfig } from '@/utils/auth'

const printQuestionnaireDialog = ref()

// Open confirmation dialog
function openPrintDialog() {
  printQuestionnaireDialog.value.visible = true
}

// Print questionnaire
async function print() {
  try {
    // Clear display message
    displayMessage.value.isShown = false

    // Get questionnaire file
    const result = await axios.get(
      '/api/questionnaire/file',
      getCSRFConfig({ responseType: 'blob' })
    )
    // Create download link and click it
    const url = window.URL.createObjectURL(new Blob([result.data]))
    const link = document.createElement('a')
    link.href = url
    link.setAttribute('download', `mg_b2b_questionnaire.pdf`)
    document.body.appendChild(link)
    link.click()
    // Clean up
    window.URL.revokeObjectURL(url)
    printQuestionnaireDialog.value.visible = false
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    } else if (error instanceof Error) {
      displayMessage.value.message = error.message
    } else {
      displayMessage.value.message = t('error.unknown')
    }
    displayMessage.value.isShown = true
  }
}

// ---------------------------------------------

// Questionnaire Page --------------------------

import { useQuestionnaire } from '@/composables/questionnaire'
const {
  id: questionnaireId,
  listOfQuestions,
  questionnaires,
  finishState,
  getCurrentAnswersByPageIndex,
  getQuestionnaireAnswers,
} = useQuestionnaire()

const { isLoading, setLoading } = useLoading()

const confirming = ref<boolean>(false)
const success = ref<boolean>(false)
const editable = ref<boolean>(true)

const incompletePage = computed(() => {
  const page = questionnaires.value.findIndex((page) => {
    return Object.entries(page)
      .filter(([key, q]) => isRequired(q, key))
      .some(([_, q]) => q.answer === null || !q.answer?.length)
  })
  return page === -1 ? 1 : page + 1
})

const pageIndex = computed(() => parseInt(route.query.page as string) - 1)

const neighbor = computed(() => {
  let prev: number | null = pageIndex.value
  let next: number | null = pageIndex.value + 2
  if (prev < 1) prev = null
  if (next > questionnaires.value.length) next = null
  return { prev, next }
})

const questionsInPage = computed(() => {
  return questionnaires.value[pageIndex.value]
})

const completed = computed(() => {
  return Object.values(finishState.value).every((state) => state)
})

async function handleNextPage() {
  // If last page, open confirmation modal, otherwise, go to next page
  if (pageIndex.value === questionnaires.value.length - 1) return (confirming.value = true)
  const submitted = await submit()
  if (!submitted) return
  clearDirty()
  router.push({ query: { ...route.query, page: neighbor.value.next } })
}

async function handleFinishQuestionnaire() {
  let submitted
  if (!completed.value) submitted = await submit()
  if (!submitted) return
  clearDirty()
  router.push({ query: { ...route.query, page: 1 } })
  success.value = true
}

import { clearRegistrationStoreAndPersist } from '@/stores/kitRegistration'

function handleSuccessfulLeave() {
  clearRegistrationStoreAndPersist()
  router.push({ name: 'kits' })
}

async function initAnswers() {
  try {
    // Get questionnaire answers
    await getQuestionnaireAnswers(props.hashCode)

    // Check if previous page is finished
    const isPreviousFinished = neighbor.value.prev
      ? !!finishState.value[`finish_p${neighbor.value.prev}` as keyof typeof finishState.value]
      : true
    if (!route.query.page || !isPreviousFinished) {
      route.meta.bypass = true
      router.replace({ query: { ...route.query, page: incompletePage.value } })
    }

    // Trigger auto-fill
    fill_q3_3()
  } catch (error) {
    editable.value = false
    displayMessage.value.severity = 'error'
    displayMessage.value.message = t('error.getQuestionnaire')
    displayMessage.value.isShown = true
  } finally {
    setLoading(false)
  }
}

watch(
  () => pageIndex.value,
  () => (displayMessage.value.isShown = false),
  { immediate: true }
)

initAnswers()

// ---------------------------------------------

// Form ----------------------------------------

import { scrollToTop } from '@/utils/screen'

import { useLoading } from '@/composables/loading'
const { isLoading: isSubmitLoading, setLoading: setSubmitLoading } = useLoading(false)

const isCompletelyFilled = computed(() => checkCompletelyFilled())

const isShowNextButton = computed(
  () => (completed.value && pageIndex.value !== questionnaires.value.length - 1) || !completed.value
)

const nextButtonState = computed(() => pageIndex.value === questionnaires.value.length - 1)

const completePercentage = computed(() => {
  // Get total number of questions (without disabled questions and not required questions)
  const numberOfQuestions = Object.entries(listOfQuestions.value).filter(
    ([key, q]) => !isDisabledQuestion(key) && isRequired(q, key)
  ).length
  // Get number of filled questions
  const numberOfFilledQuestions = Object.entries(listOfQuestions.value).filter(
    ([key, q]) => !isDisabledQuestion(key) && isRequired(q, key) && (q.answer || q.answer?.length)
  ).length
  // Calculate percentage
  if (completed.value) return 100
  return Math.round((numberOfFilledQuestions / numberOfQuestions) * 100)
})

function checkCompletelyFilled(index: number | undefined = undefined) {
  const questions = questionnaires.value[index || index === 0 ? index : pageIndex.value]
  for (const key in questions) {
    const question = questions[key]
    // If question is required and not filled (text: using `answer` property, choice: using `length` property)
    if (isRequired(question, key) && (!question.answer || !question.answer?.length)) return false
  }
  return true
}

// Submit questionnaire
async function submit() {
  try {
    // Clear display message
    displayMessage.value.isShown = false

    // Prevent multiple submission
    if (isSubmitLoading.value) return
    setSubmitLoading(true)

    // Submit answers
    const body = {
      questionnaire_id: questionnaireId.value,
      page: pageIndex.value + 1,
      answers: getCurrentAnswersByPageIndex(pageIndex.value),
    }
    await axios.put('/api/questionnaire/answer', body, getCSRFConfig())

    // Update finish state
    finishState.value[`finish_p${pageIndex.value + 1}` as keyof typeof finishState.value] = true
    return true
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    } else {
      displayMessage.value.message = t('error.unknown')
    }
    displayMessage.value.isShown = true
    scrollToTop()
  } finally {
    setSubmitLoading(false)
  }
}

// ---------------------------------------------

// Unsaved changes -----------------------------

import { useDirty } from '@/composables/dirty'
const { setDirty, clearDirty } = useDirty()

watch(questionnaires.value, () => completed.value || setDirty())

function handlePreviousPage() {
  clearDirty()
  router.push({ query: { ...route.query, page: neighbor.value.prev } })
}

// Scroll to top when page changes
watch(
  () => pageIndex.value,
  async () => {
    await nextTick()
    scrollToTop()
  }
)

// ---------------------------------------------

// Timeline ------------------------------------

const timeline = computed(() => {
  return { processes: qtnProcesses.value, currentIndex: parseInt(route.query.page as string) - 1 }
})

const completedPageState = computed(() => {
  const completes = questionnaires.value.map((page, index) => {
    const isComplete = Object.entries(page)
      .filter(([key, q]) => isRequired(q, key))
      .every(([_, q]) => q.answer !== null && q.answer?.length)
    return isComplete ? index : null
  })
  return completes.filter((c) => c !== null) as number[]
})

// ---------------------------------------------

// Config --------------------------------------

import { qtnProcesses } from '../configs/qtnConfig'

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
    image: choice.image,
  })) as IChoice[]
}

// ---------------------------------------------

// Tags Input ----------------------------------

const tempInput = ref<string>('')

function handlePressEnter(e: KeyboardEvent) {
  const elem = e.target as HTMLInputElement
  const question = questionnaires.value[pageIndex.value][elem.id] as IQuestion
  const tags = question.answer as string[]
  if (tempInput.value && !tags.includes(tempInput.value)) tags.push(tempInput.value)
  tempInput.value = ''
}

function handleTagRemove(_: string, index: number, id: string) {
  const question = questionnaires.value[pageIndex.value][id] as IQuestion
  if (!question.answer) return
  ;(question.answer as string[]).splice(index, 1)
}

// ---------------------------------------------

// Condition -----------------------------------

function isDisabledQuestion(key: string) {
  // If completed or not editable, all questions are disabled, otherwise, check each question
  if (!editable.value || completed.value) return true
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
function fill_q3_3() {
  const q3_3 = questionnaires.value[2].q3_3
  if (props.customer.gender === 'male') q3_3.answer = 'ไม่ใช่'
}
watch(props.customer, () => fill_q3_3())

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
