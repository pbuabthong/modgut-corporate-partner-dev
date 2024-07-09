<template>
  <div class="tw-flex tw-justify-center">
    <div
      class="tw-font-medium tw-text-2xl tw-text-white tw-absolute tw-top-0 tw-z-10"
      style="transform: translateY(-3.25rem)"
    >
      <div class="tw-flex tw-flex-col tw-items-center">
        <p>{{ t('title.previewLogoWebsite') }}</p>
        <i class="fa-solid fa-arrow-down"></i>
      </div>
    </div>
    <div
      class="tw-relative tw-h-10 tw-max-w-[7rem] rounded tw-flex tw-items-center tw-justify-center"
      style="background-color: #bfd2d1"
    >
      <div :style="{ width: `${width}px` }" class="tw-max-h-[3rem]">&nbsp;</div>
      <img
        ref="logoImage"
        :src="src"
        class="tw-absolute tw-px-3 tw-py-2 tw-max-h-[3rem] -tw-top-1"
      />
    </div>
  </div>
</template>

<script lang="ts" setup>
import { ref } from 'vue'
import { useI18n } from 'vue-i18n'
const { t } = useI18n()
const props = defineProps({
  src: {
    type: String,
    require: true,
  },
})
const width = ref(0)
function getImageWidth() {
  const img = new Image()
  if (props.src) {
    // Add null check
    img.src = props.src
    img.onload = () => {
      width.value = img.width
    }
  }
}
getImageWidth()
</script>
