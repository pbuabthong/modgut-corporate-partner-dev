<template>
  <div>
    <Dialog v-model:visible="visible" modal :draggable="false" :closable="false" class="lg:tw-w-1/4 sm:tw-w-3/5 tw-w-4/5">
      <div v-if="haveInputBox" class="tw-border-b">
        <Header :icon="icon" :title="header"></Header>
      </div>
      <div v-else
        :class="{
          'tw-bg-emerald-500': type === 'success',
          'tw-bg-rose-500': type === 'error',
          'tw-bg-amber-300': type === 'warning',
          'tw-bg-pri-500': type === 'info',
        }"
        class="tw-w-24 tw-h-24 tw-rounded-full tw-text-white tw-flex tw-items-center tw-justify-center tw-mx-auto"
      >
        <i 
          :class="{
            'fa-check': type === 'success',
            'fa-times': type === 'error',
            'fa-exclamation': type === 'warning',
            'fa-info': type === 'info',
          }"
          class="fa-solid tw-text-6xl"
        ></i>
      </div>
      <div class="tw-my-8">
        <slot></slot>
      </div>
      <slot name="action">
        <InputBox
        v-if="haveInputBox"
        :id="displayRole"
        label="ชื่อบทบาท"
        v-model="displayRole"
        class="tw-pb-5"
      ></InputBox>
        <div class="tw-flex tw-items-center tw-justify-center tw-gap-2 tw-mt-6">
          <Button
            @click="visible = false"
            :label="t(noLabel)"
            icon="fa-solid fa-caret-left"
            rounded
            buttonType="leftSlash"
            class="c-btn-slate"
          />
          <Button
            @click=";(visible = false), $emit('confirm'), addNewRole()"
            :label="t(yesLabel)"
            icon="fa-solid fa-caret-right"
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
import { PropType, ref, watch } from 'vue'
import Dialog from 'primevue/dialog'
import InputBox from '@/components/InputBox.vue'
import Header from '@/components/Header.vue'

import { Severity } from '@/types'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const props = defineProps({
  visible: { type: Boolean, required: true },
  type: { type: String as PropType<Severity>, default: 'info' },
  noLabel: { type: String, default: 'common.no' },
  yesLabel: { type: String, default: 'common.yes' },
  disabled: { type: Boolean, default: false },
  haveInputBox : {type: Boolean, default:false},
  header : {type: String, default: 'title'},
  icon: { type: String },
})

const displayRole = ref('')
const emit = defineEmits(['update:visible', 'confirm'])

const visible = ref(false)
watch(
  () => props.visible,
  (val) => (visible.value = val)
)
watch(visible, (val) => emit('update:visible', val))

function addNewRole(){
  emit('newRole' as any, displayRole.value)
  displayRole.value = ""
}

</script>
