import { RouteLocationNormalizedLoaded } from 'vue-router'

export let isDirty = false

// Set dirty flag to true, allow browser to prompt user before leaving the page
export function setDirty(route: RouteLocationNormalizedLoaded) {
  isDirty = true
  window.onbeforeunload = () => ''
  route.meta.isDirty = true
}
