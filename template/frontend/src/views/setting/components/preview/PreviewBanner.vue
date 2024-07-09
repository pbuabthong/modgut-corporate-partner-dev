<template>
  <div
    class="tw-font-medium tw-text-2xl tw-text-white tw-absolute tw-top-40 tw-z-10"
    style="transform: translateY(-3.25rem)"
  >
    <div class="tw-flex tw-flex-col tw-items-center">
      <p>{{ t('title.previewLogoBanner') }}</p>
    </div>
  </div>
  <canvas ref="canvas" style="transform: scale(50%)"></canvas>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const props = defineProps({
  src: {
    type: String,
    required: true,
  },
})

const canvas = ref<HTMLCanvasElement | null>(null)

onMounted(() => {
  createBanner()
})

async function createBanner() {
  if (!canvas.value) return

  const ctx = canvas.value.getContext('2d')
  if (!ctx) return

  const banner = new Image()
  banner.src = '/images/preview-banner.png'
  await banner.decode()

  const partner_logo = new Image()
  partner_logo.src = props.src
  await partner_logo.decode()

  canvas.value.width = banner.width
  canvas.value.height = banner.height

  let new_width
  let new_height

  const max_width = 450
  if (partner_logo.width != max_width) {
    const cal_scale = max_width / partner_logo.width
    new_width = partner_logo.width * cal_scale
    new_height = partner_logo.height * cal_scale
    partner_logo.width = new_width
    partner_logo.height = new_height
  }

  const center_width = partner_logo.width / 2
  const center_height = banner.height / 2 - partner_logo.height / 2

  ctx.drawImage(banner, 0, 0)

  if (new_width && new_height) {
    ctx.drawImage(partner_logo, 333 - center_width, center_height, new_width, new_height)
  } else {
    ctx.drawImage(partner_logo, 333 - center_width, center_height)
  }
}
</script>
