<template>
  <div>
    <Container :title="t('template', { th: 'ตัวอย่างคอนเทนเนอร์', en: 'Container Example' })">
      <FilterPanel />
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import Container from '@/components/Container.vue'
import FilterPanel from '@/components/FilterPanel.vue'
</script>
