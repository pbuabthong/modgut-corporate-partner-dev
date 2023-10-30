import { ref } from 'vue'
import { onBeforeRouteLeave } from 'vue-router'
import { useI18n } from 'vue-i18n'

export function useDirty() {
  const isDirty = ref(false)
  const { t } = useI18n()

  onBeforeRouteLeave((_, __, next) => {
    if (!isDirty.value) return next()
    if (window.confirm(t('instruction.willNotSaveChange'))) return next()
    return next(false)
  })

  function setDirty() {
    isDirty.value = true
    window.onbeforeunload = () => true
  }

  function clearDirty() {
    isDirty.value = false
    window.onbeforeunload = null
  }

  return { isDirty, setDirty, clearDirty }
}
