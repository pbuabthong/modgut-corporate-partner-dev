import { AxiosError } from 'axios'

interface IResponseError {
  error: string
  error_i18n: string
}

export function getResponseErrorMessage(error: AxiosError) {
  const data = error.response?.data as IResponseError
  const result = { isI18n: false, message: '' }
  if (data.error_i18n) {
    result.isI18n = true
    result.message = `error.${data.error_i18n}`
  } else if (data.error) {
    result.message = data.error
  } else {
    result.message = error.message
  }
  return result
}
