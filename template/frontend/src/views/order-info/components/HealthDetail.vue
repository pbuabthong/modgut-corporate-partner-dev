<template>
  <div>
    <Container :title="t('title.healthInfo')" bordered> </Container>
  </div>
</template>
<script lang="ts" setup>
import Container from '@/components/Container.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()
</script>
