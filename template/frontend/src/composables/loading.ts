import { ref } from 'vue'

export function useLoading(initState: boolean | undefined = true) {
  const isLoading = ref<boolean>(initState)
  const loadError = ref<string>('')

  function setLoading(state: boolean) {
    isLoading.value = state
  }

  return { isLoading, loadError, setLoading }
}
