<template>
  <div class="text-3xl">
    {{ t('helloWorld') }}
  </div>
</template>
<script lang="ts" setup>
import { useI18n } from 'vue-i18n'
const { t } = useI18n()
</script>