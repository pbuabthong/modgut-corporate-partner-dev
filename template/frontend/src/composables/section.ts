import { ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'

export function useSection(base: string) {
  const router = useRouter()
  const route = useRoute()

  const section = ref((route.query.section as string) || '')
  // Watch change of the section from the selector and update the query
  watch(section, (val) => router.replace({ query: { ...route.query, section: val } }))
  watch(
    () => route.query.section,
    (val) => (section.value = val as string)
  )
  // Redirect to info section if no section is specified
  if (!route.query.section) router.replace({ query: { ...route.query, section: base } })

  return { section }
}
