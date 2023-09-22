<template>
  <div
    :class="color" class="tw-h-10 tw-max-w-[10rem] rounded tw-flex tw-items-center tw-justify-center"
  >
    <img :src="src" class="tw-px-3 tw-py-2 tw-max-h-[3rem]" />
  </div>
</template>

<script lang="ts" setup>
defineProps({
  src: { type: String, default: '\images\logo.webp' },
  color: { type: String, default: 'tw-bg-white/75'}
})
</script>
