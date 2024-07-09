<template>
  <div class="tw-my-6">
    <ProgressBar :value="value"></ProgressBar>
  </div>
</template>
<script lang="ts" setup>
import ProgressBar from 'primevue/progressbar'

defineProps({
  value: { type: Number, default: -1 },
})

// import { useI18n } from 'vue-i18n'
// const { t } = useI18n()
</script>
