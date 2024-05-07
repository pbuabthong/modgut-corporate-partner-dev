<template>
  <div
    :class="{
      'tw-bg-white/75': !light,
      'tw-bg-sec-100/75': light,
    }"
    class="tw-relative tw-h-10 tw-max-w-[7rem] rounded tw-flex tw-items-center tw-justify-center"
  >
    <div :style="{ width: `${width}px` }" class="tw-max-h-[3rem]">&nbsp;</div>
    <img
      ref="logoImage"
      :src="partnerLogoUrl"
      class="tw-absolute tw-px-3 tw-py-2 tw-max-h-[3rem] -tw-top-1"
    />
  </div>
</template>
<script lang="ts" setup>
import { ref, watch } from 'vue'

defineProps({
  light: { type: Boolean, default: false },
})

// Logo ---------------------------------------------------

import { partnerLogoUrl } from '@/stores/partner'

const logoImage = ref<HTMLImageElement>()
const width = ref(0)

function loadImage() {
  // Do nothing if partner logo URL is not set
  if (!partnerLogoUrl.value) return

  // Load image to get its width
  const image = new Image()
  image.onload = () => (width.value = image.width)
  image.src = partnerLogoUrl.value

  // Set image source
  if (!logoImage.value) return
  logoImage.value.src = partnerLogoUrl.value
}

watch(
  () => partnerLogoUrl.value,
  () => loadImage()
)

loadImage()

// --------------------------------------------------------
</script>
