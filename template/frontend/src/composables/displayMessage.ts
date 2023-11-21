import { INITIAL_DISPLAY_STATE } from '@/assets/default'
import { ref } from 'vue'

export function useDisplayMessage() {
  const displayMessage = ref({ ...INITIAL_DISPLAY_STATE })
  return { displayMessage }
}
