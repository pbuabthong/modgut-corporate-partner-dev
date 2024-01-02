import { AxiosError } from 'axios'

interface IResponseError {
  error: string
  error_i18n: string
  info: string
  key: string
}

export function getResponseErrorMessage(error: AxiosError) {
  const data = error.response?.data as IResponseError
  const result = { isI18n: false, message: '', info: '', key: '' }
  // Format error message
  if (data.error_i18n) {
    result.isI18n = true
    result.message = `error.${data.error_i18n}`
  } else if (data.error) {
    result.message = data.error
  } else {
    result.message = error.message
  }
  // Format error info
  if (data.info) result.info = `(${data.info})`
  // Format error key
  if (data.key) result.key = data.key
  return result
}
