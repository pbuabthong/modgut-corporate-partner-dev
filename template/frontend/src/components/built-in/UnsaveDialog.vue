<template>
  <div>
    <Dialog v-model:visible="value" type="warning">
      <div class="tw-text-center">
        <div class="tw-font-medium tw-text-lg tw-mb-2">{{ t('instruction.unsaveChange') }}</div>
        <div>{{ t('instruction.willNotSaveChange') }}</div>
      </div>
      <template #action>
        <div class="tw-flex tw-items-center tw-justify-center tw-gap-2">
          <Button
            @click="allowToLeave"
            :label="t('common.leave')"
            icon="fa-solid fa-caret-left"
            rounded
            buttonType="leftSlash"
            class="c-btn-slate"
          />
          <Button
            @click="value = false"
            :label="t('common.continue')"
            icon="fa-solid fa-caret-right"
            rounded
            buttonType="rightSlash"
            class="c-btn-pri"
          />
        </div>
      </template>
    </Dialog>
  </div>
</template>
<script lang="ts" setup>
import { ref, watch } from 'vue'
import Dialog from '@/components/Dialog.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const props = defineProps({
  visible: { type: Boolean, required: true },
})
const emit = defineEmits(['leave', 'update:visible'])

const value = ref(props.visible)
watch(
  () => props.visible,
  (val) => (value.value = val)
)
watch(value, () => emit('update:visible', value.value))

// Allow to leave the page
import { useRoute } from 'vue-router'
const route = useRoute()
function allowToLeave() {
  route.meta.isDirty = undefined
  value.value = false
  emit('leave')
}
</script>
