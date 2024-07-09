<template>
  <div class="tw-relative tw-flex tw-flex-col tw-h-full tw-justify-center">
    <div class="tw-grid tw-grid-cols-12 tw-gap-3 tw-items-center tw-justify-center tw-w-full">
      <div class="tw-text-lg tw-mb-3 lg:tw-col-span-7 tw-col-span-12">{{ t('title.logo') }}</div>
      <SwitchToggler
        v-model="hasLogo"
        :onLabel="t('webSetting.logo[0]')"
        :offLabel="t('webSetting.logo[1]')"
        disabledOffColor="tw-text-slate-500 tw-bg-slate-100"
        :disabled="disabled"
        class="tw-justify-self-end lg:tw-col-span-5 tw-col-span-12 tw-mb-3"
      >
      </SwitchToggler>
    </div>
    <div
      id="logo-container"
      :class="{
        'tw-h-56 tw-p-6 tw-border-pri-900': hasLogo,
        'tw-p-1 tw-border-slate-600 tw-mt-6': !hasLogo,
      }"
      class="tw-border-8 tw-rounded-lg tw-mb-4 tw-flex tw-items-center tw-justify-center tw-bg-pri-50 tw-relative"
    >
      <SmallButton
        v-if="displaySource"
        id="preview-logo-button"
        icon="fa-solid fa-magnifying-glass"
        :label="t('action.viewPreview')"
        class="tw-absolute tw-top-22 tw-bg-pri-900 tw-text-white tw-z-10"
        @click="toggleDisplayLogoPreview"
      />
      <img id="logo" v-if="displaySource" :src="displaySource" class="tw-max-h-48" />
    </div>
    <div class="tw-relative tw-bg-pri-900 tw-p-6 tw-rounded-lg">
      <template v-if="!disabled">
        <div class="c-bread-cut"></div>
        <div class="c-btn-upload-shadow"></div>
        <button
          @click="hasLogo && fileInput?.click()"
          :class="{
            'tw-cursor-default': disabled,
            'c-btn hover:tw-bg-pri-950': hasLogo && !disabled,
            'tw-bg-pri-900': hasLogo,
            'tw-bg-slate-600 tw-cursor-not-allowed': !hasLogo,
          }"
          class="c-btn-upload tw-flex tw-justify-center tw-items-center tw-z-50"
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
        v-model="name"
        type="text"
        caseConverter="apa"
        :label="t('title.partnerNameEN')"
        readOnly
        :disabled="disabled"
        class="tw-text-white tw-mt-3"
      />
    </div>
    <input
      ref="fileInput"
      type="file"
      @change="handleFileSelect"
      accept="image/jpg,image/jpeg,image/png"
      class="tw-hidden"
    />
  </div>
  <div class="card flex justify-content-center">
    <Galleria
      v-model:visible="displayLogoPreview"
      :value="types"
      :numVisible="2"
      containerStyle="justify-content: start"
      :circular="true"
      :fullScreen="true"
      :showItemNavigators="true"
      :showThumbnails="false"
    >
      <template #item="slotProps">
        <PreviewMain :src="displaySource" v-if="slotProps.item.type == 'logo'" />
        <PreviewBanner :src="displaySource" v-if="slotProps.item.type == 'email'" />
      </template>
      <template #closeicon>
        <i class="pi pi-times tw-text-lg"></i>
      </template>
    </Galleria>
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
#logo-container:hover #preview-logo-button {
  opacity: 1;
}

#logo-container #preview-logo-button {
  opacity: 0;
}

#logo-container:hover #logo {
  filter: blur(2px);
}
</style>
<script lang="ts" setup>
import { computed, PropType, ref, watch } from 'vue'

import PreviewBanner from '../components/preview/PreviewBanner.vue'
import PreviewMain from '../components/preview/PreviewMain.vue'
import Galleria from 'primevue/galleria'
import InputBox from '@/components/InputBox.vue'
import SwitchToggler from '@/components/SwitchToggler.vue'
import SmallButton from '@/components/SmallButton.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const props = defineProps({
  name: { type: String, required: true },
  logo: { type: File as PropType<File | undefined> },
  logoUrl: { type: String, default: '' },
  uploadedLogoUrl: { type: String, default: '' },
  disabled: { type: Boolean, default: false },
})
const emit = defineEmits([
  'update:logo',
  'update:logoUrl',
  'update:name',
  'update:invalid',
  'update:errorMessage',
])

const name = computed<string>({
  get() {
    return props.name
  },
  set(value) {
    emit('update:name', value)
  },
})

const logoFile = computed<File | undefined>({
  get() {
    return props.logo
  },
  set(value) {
    emit('update:logo', value)
  },
})

const logoUrl = computed<string>({
  get() {
    return props.logoUrl
  },
  set(value) {
    emit('update:logoUrl', value)
  },
})

// Previewer -------------------------------------------------------

const types = ref([{ type: 'logo' }, { type: 'email' }])
const displayLogoPreview = ref(false)

function toggleDisplayLogoPreview() {
  displayLogoPreview.value = !displayLogoPreview.value
}

// -----------------------------------------------------------------

// File Input ------------------------------------------------------

const fileInput = ref<HTMLInputElement>()

function handleFileSelect(event: Event) {
  const target = event.target as HTMLInputElement
  if (!target.files) return
  logoFile.value = target.files[0]
  logoUrl.value = URL.createObjectURL(target.files[0])
}

// -----------------------------------------------------------------

// Logo ------------------------------------------------------------

const hasLogo = ref<boolean>(false)

const displaySource = computed(() => {
  if (logoFile.value) return logoUrl.value
  if (logoUrl.value) return props.uploadedLogoUrl || logoUrl.value
  return ''
})

// Clear the file if the logo is disabled
watch(
  () => hasLogo.value,
  (has) => {
    // Prevent clearing the file if the logo is enabled
    if (has) return
    // Clear the file
    logoFile.value = undefined
    logoUrl.value = ''
    // Clear the preview image
    const element = document.getElementById('image') as HTMLImageElement
    if (!element) return
    element.setAttribute('src', '')
  }
)

watch(
  () => logoUrl.value,
  () => {
    hasLogo.value = !!logoUrl.value // Set the logo state
    if (fileInput.value && !hasLogo.value) fileInput.value.value = '' // Clear the file input
  },
  { immediate: true }
)

// -----------------------------------------------------------------
</script>
