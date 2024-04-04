<template>
  <div>
    <Dialog
      v-model:visible="visible"
      modal
      :draggable="false"
      :closable="false"
      class="2xl:tw-w-1/4 lg:tw-w-2/4 sm:tw-w-3/5 tw-w-4/5"
    >
      <template #header>
        <div v-if="header" class="tw-flex-1 tw-border-b tw-pb-3">
          <Header :icon="icon" :title="header"></Header>
        </div>
      </template>
      <div
        v-if="!header"
        :class="{
          'tw-bg-emerald-500': type === 'success',
          'tw-bg-rose-500': type === 'error',
          'tw-bg-amber-300': type === 'warn',
          'tw-bg-pri-500': type === 'info',
        }"
        class="tw-w-24 tw-h-24 tw-rounded-full tw-text-white tw-flex tw-items-center tw-justify-center tw-mx-auto"
      >
        <i
          :class="{
            'fa-check': type === 'success',
            'fa-times': type === 'error',
            'fa-exclamation': type === 'warn',
            'fa-info': type === 'info',
          }"
          class="fa-solid tw-text-6xl"
        ></i>
      </div>
      <div :class="{ 'tw-my-8': !header }">
        <slot>
          <div :class="{ 'tw-text-center': centered }">{{ message }}</div>
        </slot>
      </div>
      <slot name="action">
        <div class="tw-flex tw-items-center tw-justify-center tw-gap-2 tw-mt-6">
          <Button
            @click="handleClose()"
            :label="t(noLabel)"
            :icon="noIcon"
            rounded
            buttonType="leftSlash"
            class="c-btn-slate"
          />
          <Button
            v-if="!onlyClose"
            @click="handleConfirm"
            :label="t(yesLabel)"
            :icon="yesIcon"
            rounded
            buttonType="rightSlash"
            :disabled="disabled"
            class="c-btn-pri"
          />
        </div>
      </slot>
    </Dialog>
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed } from 'vue'

import Dialog from 'primevue/dialog'
import Header from '@/components/Header.vue'

import { Severity } from '@/types'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const props = defineProps({
  visible: { type: Boolean, required: true },
  type: { type: String as PropType<Severity>, default: 'info' },
  noLabel: { type: String, default: 'common.no' },
  yesLabel: { type: String, default: 'common.yes' },
  noIcon: { type: String, default: 'fa-solid fa-caret-left' },
  yesIcon: { type: String, default: 'fa-solid fa-caret-right' },
  disabled: { type: Boolean, default: false },
  header: { type: String, default: '' },
  icon: { type: String },
  centered: { type: Boolean, default: false },
  message: { type: String, default: '' },
  onlyClose: { type: Boolean, default: false },
  closeOnConfirm: { type: Boolean, default: true },
})

const emit = defineEmits(['update:visible', 'confirm', 'close'])

const visible = computed({
  get() {
    return props.visible
  },
  set(value) {
    emit('update:visible', value)
  },
})

function handleClose() {
  visible.value = false
  emit('close')
}

function handleConfirm() {
  emit('confirm')
  if (props.closeOnConfirm) handleClose()
}

defineExpose({ handleClose })
</script>
