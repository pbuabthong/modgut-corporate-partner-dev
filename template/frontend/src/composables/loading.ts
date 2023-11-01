import { ref } from 'vue'

export function useLoading() {
  const isLoading = ref(true)

  function setLoading(state: boolean) {
    isLoading.value = state
  }

  return { isLoading, setLoading }
}
