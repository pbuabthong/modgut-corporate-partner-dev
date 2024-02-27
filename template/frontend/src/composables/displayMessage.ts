import { INITIAL_DISPLAY_STATE } from '@/assets/default'
import { IDisplayMessage } from '@/types'
import { ref } from 'vue'

export function useDisplayMessage(initialMessage: IDisplayMessage | undefined = undefined) {
  const displayMessage = ref({ ...INITIAL_DISPLAY_STATE })

  function resetDisplayMessage() {
    displayMessage.value = { ...INITIAL_DISPLAY_STATE }
  }

  if (initialMessage) {
    displayMessage.value = { ...initialMessage }
  }

  return { displayMessage, resetDisplayMessage }
}
