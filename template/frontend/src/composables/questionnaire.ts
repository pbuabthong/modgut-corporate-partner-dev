import { ref, computed } from 'vue'
import axios from 'axios'

import questionnaire from '@/assets/json/questionnaire.json' assert { type: 'json' }
import { IQuestion, IQuestionnaire, IQuestionnaireAnswer } from '@/types/data'
import { getCSRFConfig } from '@/utils/auth'

export function useQuestionnaire() {
  const id = ref<number>()
  const questionnaires = ref<IQuestionnaire[]>(questionnaire as unknown as IQuestionnaire[])
  const finishState = ref({
    finish_p1: false,
    finish_p2: false,
    finish_p3: false,
    finished_questionnaire: false,
  })

  const listOfQuestions = computed<{ [key: string]: IQuestion }>(() => {
    const object: { [key: string]: any } = {}
    questionnaires.value.forEach((page) => {
      for (const [key, q] of Object.entries(page)) {
        object[key] = q
      }
    })
    return object
  })

  function getCurrentAnswersByPageIndex(index: number) {
    const object: { [key: string]: any } = {}
    Object.entries(questionnaires.value[index]).forEach(([key, q]) => (object[key] = q.answer))
    return object
  }

  function mapAnswerToQuestion(answers: IQuestionnaireAnswer) {
    Object.entries(listOfQuestions.value).forEach(([key, q]) => {
      const answer = answers[key]
      const isArrayType = ['tags', 'checkbox'].includes(q.type)
      q.answer = isArrayType && answer ? (answer as string).split('|') : answer
    })
  }

  async function getQuestionnaireAnswers(hash_code: string) {
    // Fetch data
    const params = { params: { hash_code } }
    const result = await axios.get('/api/questionnaire/answer', params)

    // Set values
    id.value = result.data.id
    mapAnswerToQuestion(result.data)

    // Map finish state
    Object.entries(finishState.value).forEach(([key, _]) => {
      finishState.value[key as keyof typeof finishState.value] = result.data[key]
    })

    // Store finish state
    finishState.value.finished_questionnaire = result.data.finished_questionnaire

    // Save the start timestamp if not exists
    if (!result.data.start_qtn) {
      const body = { hash_code: hash_code }
      await axios.post(`/api/questionnaire/answer`, body, getCSRFConfig())
    }

    return result.data as IQuestionnaireAnswer
  }

  return {
    id,
    questionnaires,
    listOfQuestions,
    finishState,
    getCurrentAnswersByPageIndex,
    getQuestionnaireAnswers,
  }
}
