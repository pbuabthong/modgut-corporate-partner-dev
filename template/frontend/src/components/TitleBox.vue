<template>
  <div class="tw-flex tw-font-medium">
    <div class="tw-bg-slate-200 tw-px-4 tw-py-3 tw-rounded-lg">
      {{ title }}
    </div>
  </div>
</template>
<script lang="ts" setup>
defineProps({
  title: { type: String, required: true },
})
</script>
