import { IQuestionnaire } from '@/types/data'
import questionnaire from '@/assets/json/questionnaire.json' assert { type: 'json' }

export const questionnaireTemplate = questionnaire as unknown as IQuestionnaire[]
