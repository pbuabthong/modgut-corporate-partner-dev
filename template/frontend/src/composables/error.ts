import { ref, watch } from 'vue'
import { AxiosError } from 'axios'

import { useI18n } from 'vue-i18n'

import { IFormValidationState } from '@/types/form'
import { getInvalidKeys, setFormValidationStates } from '@/utils/form'
import { ErrorReport, ValidationError } from 'joi'

interface IResponseError {
  error: string
  error_i18n: string
  info: string
  key: string
}

/**
 * Composable function to handle form validation error
 * @param resetValidationStateCallback: Callback function to reset validation state
 * @returns
 */
export function useError(resetValidationStateCallback: () => void = () => {}) {
  const { t } = useI18n()

  const validationState = ref<IFormValidationState>(setFormValidationStates([]))
  const validationError = ref<ValidationError>()

  // Get response error message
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

  // Initialize form validation state
  function initValidationState(dataKeys: string[], state: boolean = false) {
    validationState.value = setFormValidationStates(dataKeys, state)
  }

  // Reset validation state
  function resetValidationState() {
    resetValidationStateCallback()
    Object.keys(validationState.value).forEach((key: keyof IFormValidationState) => {
      validationState.value[key].state = false
      validationState.value[key].message = ''
    })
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

  // Watch validation error, and update validation state
  watch(validationError, (ve: ValidationError | undefined) => {
    if (!ve) return resetValidationState()
    const invalidKeys = getInvalidKeys(ve)
    invalidKeys.forEach((k) => {
      validationState.value[k as string].state = true
      const message = ve.details.find((d) => d.context?.label === k)?.message
      validationState.value[k as string].message = message as string
    })
  })

  return {
    getResponseErrorMessage,
    initValidationState,
    convertToValidationError,
    resetValidationState,
    validationState,
    validationError,
  }
}
