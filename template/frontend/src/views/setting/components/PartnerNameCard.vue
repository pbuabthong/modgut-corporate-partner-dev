<template>
  <div class="tw-relative tw-flex tw-flex-col tw-h-full tw-justify-center">
    <div class="tw-grid tw-grid-cols-12 tw-gap-3 tw-items-center tw-justify-center tw-w-full">
      <div class="tw-text-lg tw-mb-3 lg:tw-col-span-7 tw-col-span-12">{{ t('title.logo') }}</div>
      <SwitchToggler
        v-model="hasLogo"
        @click="onlogoStatusChange()"
        :onLabel="t('webSetting.logo[0]')"
        :offLabel="t('webSetting.logo[1]')"
        disabledOffColor="tw-text-slate-500 tw-bg-slate-100"
        disabled
        class="tw-justify-self-end lg:tw-col-span-5 tw-col-span-12 tw-mb-3"
      >
      </SwitchToggler>
    </div>
    <div
      :class="{
        'tw-h-56 tw-p-6 tw-border-pri-900': hasLogo,
        'tw-p-1 tw-border-slate-600 tw-mt-6': !hasLogo,
      }"
      class="tw-border-8 tw-rounded-lg tw-mb-4 tw-flex tw-items-center tw-justify-center"
    >
      <img v-if="file" :src="logoUrl" class="tw-max-h-32" />
    </div>
    <div class="tw-relative tw-bg-pri-900 tw-p-6 tw-rounded-lg">
      <template v-if="!disabled">
        <div class="c-bread-cut"></div>
        <div class="c-btn-upload-shadow"></div>
        <button
          :class="{
            'tw-cursor-default': disabled,
            'c-btn hover:tw-bg-pri-950': hasLogo && !disabled,
            'tw-bg-pri-900': hasLogo,
            'tw-bg-slate-600 tw-cursor-not-allowed': !hasLogo,
          }"
          class="c-btn-upload tw-flex tw-justify-center tw-items-center"
        >
          <span
            v-if="!disabled"
            :class="{
              'tw-text-white': hasLogo,
              'tw-text-slate-500': !hasLogo,
            }"
          >
            <i class="fa-solid fa-upload fa-xl"></i>
          </span>
        </button>
      </template>
      <InputBox
        id="partner-name"
        :modelValue="name"
        type="text"
        :label="t('title.partnerNameEN')"
        readOnly
        disabled
        class="tw-text-white tw-mt-3"
      />
    </div>
  </div>
</template>
<style scoped>
.c-btn-upload {
  @apply tw-absolute tw-w-20 tw-h-20 tw-rounded-full tw-top-[-4.5rem] tw-left-1/2 tw-origin-center -tw-translate-x-10 tw-translate-y-2;
}
.c-btn-upload-shadow {
  @apply tw-absolute tw-w-24 tw-h-24 tw-rounded-full tw-bg-slate-900/30 tw-top-[-4.5rem] tw-left-1/2 tw-origin-center -tw-translate-x-12;
}
.c-bread-cut {
  @apply tw-w-24 tw-h-24 tw-bg-gradient-to-b tw-from-transparent tw-via-transparent tw-to-white tw-via-40% tw-to-50% tw-rounded-full tw-mx-auto -tw-mt-20;
}
</style>
<script lang="ts" setup>
import { computed, PropType } from 'vue'

import InputBox from '@/components/InputBox.vue'
import SwitchToggler from '@/components/SwitchToggler.vue'

const props = defineProps({
  name: { type: String, required: true },
  logo: { type: File as PropType<File | undefined> },
  disabled: { type: Boolean, default: false },
})
const emit = defineEmits(['update:logo'])

const file = computed<File | undefined>({
  get() {
    return props.logo
  },
  set(value) {
    emit('update:logo', value)
  },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Logo ------------------------------------------------------------

const hasLogo = computed(() => !!file.value)

const logoUrl = computed(() => {
  if (file.value) {
    return URL.createObjectURL(file.value)
  }
  return ''
})

function onlogoStatusChange() {
  if (hasLogo) {
    file.value = undefined
    const element = document.getElementById('image') as HTMLImageElement
    element.setAttribute('src', '')
  }
}

// -----------------------------------------------------------------
</script>
