import { ref, computed } from 'vue'
import axios from 'axios'
import questionnaire from '@/assets/json/questionnaire.json' assert { type: 'json' }
import { IQuestion, IQuestionnaire, IQuestionnaireAnswer } from '@/types/data'

export function useQuestionnaire() {
  const id = ref<number>()
  const questionnaires = ref<IQuestionnaire[]>(questionnaire as unknown as IQuestionnaire[])

  const listOfQuestions = computed<{ [key: string]: IQuestion }>(() => {
    const object: { [key: string]: any } = {}
    questionnaires.value.forEach((page) => {
      for (const [key, q] of Object.entries(page)) {
        object[key] = q
      }
    })
    return object
  })

  const incompletePage = computed(() => {
    const page = questionnaires.value.findIndex((page) => {
      return Object.values(page)
        .filter((q) => q.required)
        .some((q) => q.answer === null || !q.answer?.length)
    })
    return page === -1 ? 1 : page + 1
  })

  function getCurrentAnswersByPageIndex(index: number) {
    const object: { [key: string]: any } = {}
    Object.entries(questionnaires.value[index]).forEach(([key, q]) => (object[key] = q.answer))
    return object
  }

  async function getQuestionnaireAnswers(hash_code: string) {
    const params = { params: { hash_code } }
    const result = await axios.get('/api/questionnaire/answer', params)
    id.value = result.data.id
    // Map answers to questions
    Object.entries(listOfQuestions.value).forEach(([key, q]) => {
      const answer = result.data[key]
      const isArrayType = ['tags', 'checkbox'].includes(q.type)
      q.answer = isArrayType && answer ? (answer as string).split('|') : answer
    })
    return result.data as IQuestionnaireAnswer
  }

  return {
    id,
    questionnaires,
    listOfQuestions,
    incompletePage,
    getCurrentAnswersByPageIndex,
    getQuestionnaireAnswers,
  }
}
