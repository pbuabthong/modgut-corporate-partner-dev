<template>
  <button
    :class="outlined ? 'c-btn-jumbo-light' : 'c-btn-jumbo-dark'"
    class="c-btn tw-min-w-[16rem] tw-group tw-flex tw-flex-col tw-justify-start"
  >
    <div
      :class="{
        'tw-border-pri-800 group-hover:tw-border-pri-900': outlined,
      }"
      class="tw-w-32 tw-aspect-square tw-rounded-full tw-flex tw-items-center tw-justify-center tw-border-2 tw-relative"
    >
      <slot></slot>
    </div>
    <div class="tw-text-2xl tw-font-medium tw-mt-6">
      <div>{{ label }}</div>
      <div class="tw-text-sm">{{ sublabel }}</div>
    </div>
  </button>
</template>
<style scoped>
.c-btn-jumbo {
  @apply tw-px-6 tw-py-24 tw-rounded-3xl tw-border-2 tw-border-pri-800 hover:tw-border-pri-900 tw-flex tw-items-center tw-justify-center tw-shadow-lg;
}
.c-btn-jumbo-dark {
  @apply c-btn-jumbo tw-bg-pri-800 hover:tw-bg-pri-900 tw-text-white;
}
.c-btn-jumbo-light {
  @apply c-btn-jumbo tw-bg-white tw-text-pri-800 hover:tw-text-pri-900;
}
</style>
<script lang="ts" setup>
defineProps({
  label: { type: String },
  sublabel: { type: String },
  outlined: { type: Boolean, default: false },
})
</script>
