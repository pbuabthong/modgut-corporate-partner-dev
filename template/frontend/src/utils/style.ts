export function getStatusClasses(isActive: boolean) {
  if (isActive) return { color: 'tw-text-emerald-500', icon: 'fa-circle-check' }
  return { color: 'tw-text-rose-500', icon: 'fa-circle-xmark' }
}