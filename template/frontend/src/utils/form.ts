import { ValidationError } from 'joi'
import { RouteLocationNormalizedLoaded } from 'vue-router'

export let isDirty = false

// Set dirty flag to true, allow browser to prompt user before leaving the page
export function setDirty(route: RouteLocationNormalizedLoaded) {
  isDirty = true
  window.onbeforeunload = () => ''
  route.meta.isDirty = true
}

// Set dirty flag to false, remove browser prompt
export function cleanDirty(route: RouteLocationNormalizedLoaded) {
  isDirty = false
  window.onbeforeunload = null
  route.meta.isDirty = false
}

export function getInvalidKeys(ve: ValidationError) {
  if (!ve.details) return []
  return ve.details.map((d) => d.context?.label)
}

export function setFormValidationStates(keys: string[], state = false) {
  return keys.reduce((acc, key) => ({ ...acc, [key]: { state, message: '' } }), {})
}

export function areObjectsEqual(obj1:any, obj2:any) {
  const keys1 = Object.keys(obj1)
  const keys2 = Object.keys(obj2)
  if (keys1.length !== keys2.length) return false
  for (const key of keys1) {
    if (obj1[key] !== obj2[key]) return false
  }
  return true
}