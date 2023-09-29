<template>
  <div
    :class="color"
    class="tw-relative tw-h-10 tw-max-w-[10rem] rounded tw-flex tw-items-center tw-justify-center"
  >
    <img src="/images/logo-partner.webp" class="tw-opacity-0 tw-px-3 tw-py-2 tw-max-h-[3rem]" />
    <img
      src="/images/logo-partner.webp"
      class="tw-absolute tw-px-3 tw-py-2 tw-max-h-[3rem] -tw-top-1"
    />
  </div>
</template>
<script lang="ts" setup>
defineProps({
  color: { type: String, default: 'tw-bg-white/75' },
})
</script>
