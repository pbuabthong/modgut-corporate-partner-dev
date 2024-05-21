import { useI18n } from 'vue-i18n'
import { AxiosError } from 'axios'
import { ErrorReport, ValidationError } from 'joi'
import { nextTick } from 'vue'

interface IResponseError {
  error: string
  error_i18n: string
  info: string
  key: string
}

export function useError() {
  const { t } = useI18n()

  function getResponseErrorMessage(error: AxiosError) {
    const data = error.response?.data as IResponseError
    const result = { isI18n: false, message: '', key: '' }
    // Format error message
    if (data.error_i18n) {
      result.isI18n = true
      result.message = t(`error.${data.error_i18n}`, { info: data.info })
    } else if (data.error) {
      result.message = data.error
    } else {
      result.message = error.message
    }
    // Format error key
    if (data.key) result.key = data.key
    return result
  }

  function convertToValidationError(ep: ErrorReport, key: string | undefined = undefined) {
    const context = key ? { label: key } : ep.local
    const error = new ValidationError(
      ep.message,
      [
        {
          message: ep.message,
          path: ep.path,
          type: ep.code,
          context: context,
        },
      ],
      ep.value
    )
    return error
  }

  return {
    getResponseErrorMessage,
    convertToValidationError,
  }
}
