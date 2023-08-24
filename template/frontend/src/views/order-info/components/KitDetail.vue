<template>
  <div>
    <Container :title="t('title.kitInfo')" bordered>
      <div class="tw-grid tw-grid-cols-12 tw-gap-3">
        <InputBox
          v-for="(field, key) in form"
          :id="key"
          :label="t(field.label)"
          disabled
          :class="field.span"
        />
      </div>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'
import Container from '@/components/Container.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Form Config
import { config } from '../configs/kitConfig'
const form = ref(config)
</script>
