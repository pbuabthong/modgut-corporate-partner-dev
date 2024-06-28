import { computed } from 'vue'
import { useRouter } from 'vue-router'

export function useRouteMetadata() {
  const router = useRouter()

  const lastRouteName = computed(() => {
    const backUrl = router.options.history.state.back
    const route = router.resolve({ path: `${backUrl}` })
    return route.name
  })

  return { lastRouteName }
}
