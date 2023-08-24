<template>
  <div>
    <Container :title="t('title.customerInfo')" bordered>
      <template #headerRight>
        <Button
          :label="t('title.kits')"
          icon="fa-solid fa-vial"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </template>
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
import { config } from '../configs/customerConfig'
const form = ref(config)
</script>
