<template>
  <div class="tw-font-medium">
    <div :class="backgroundClass" class="tw-px-4 tw-py-3 tw-rounded-lg tw-text-base">
      {{ title }}
    </div>
  </div>
</template>
<script lang="ts" setup>
defineProps({
  title: { type: String, required: true },
  backgroundClass: { type: String, default: 'tw-bg-slate-200' },
})
</script>
