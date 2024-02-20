import { ref } from 'vue'
import { useI18n } from 'vue-i18n'
import { AxiosError } from 'axios'

import { INITIAL_DISPLAY_STATE } from '@/assets/default'
import { IDisplayMessage } from '@/types'

interface IResponseError {
  error: string
  error_i18n: string
  info: string
  key: string
}

export function useError() {
  const displayMessage = ref<IDisplayMessage>({ ...INITIAL_DISPLAY_STATE })

  const { t } = useI18n()

  function getResponseErrorMessage(error: AxiosError) {
    const data = error.response?.data as IResponseError
    const result = { isI18n: false, message: '', key: '' }
    // Format error message
    if (data.error_i18n) {
      result.isI18n = true
      result.message = t(`error.${data.error_i18n}`)
    } else if (data.error) {
      result.message = data.error
    } else {
      result.message = error.message
    }
    // Format error info
    if (data.info) result.message += ` (${data.info})`
    // Format error key
    if (data.key) result.key = data.key
    return result
  }

  return {
    displayMessage,
    getResponseErrorMessage,
  }
}
