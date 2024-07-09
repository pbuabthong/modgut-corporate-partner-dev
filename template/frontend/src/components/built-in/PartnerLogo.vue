<template>
  <div
    :class="{
      'tw-bg-white/75': !light,
      'tw-bg-sec-100/75': light,
      'tw-mr-3 tw-w-32': width,
    }"
    class="tw-relative tw-h-[2.625rem] rounded tw-flex tw-items-center tw-justify-center"
  >
    <div v-if="width" class="tw-w-32 tw-h-h-[2.625rem]">&nbsp;</div>
    <div
      class="tw-absolute tw-top-0 tw-h-[2.625rem] tw-w-full tw-flex tw-items-center tw-justify-center"
    >
      <img
        ref="logoImage"
        :src="partnerLogoUrl"
        class="tw-p-1 tw-max-h-[2.625rem] tw-max-w-[8rem]"
      />
    </div>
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
