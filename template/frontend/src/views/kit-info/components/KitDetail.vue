<template>
  <div>
    <Container :title="t('title.kitInfo')" bordered>
      <div class="tw-grid tw-grid-cols-12 tw-gap-3">
        <InputBox
          v-for="(field, key) in form"
          :id="key"
          :label="t(field.label)"
          :modelValue="data[key as keyof ITestKitInfo]"
          disabled
          :class="field.span"
        />
      </div>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { ref, PropType } from 'vue'
import Container from '@/components/Container.vue'

import { ITestKitInfo } from '@/types/data'
import { TEST_KIT_INFO_INITIATE_STATE } from '@/assets/default'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

defineProps({
  data: { type: Object as PropType<ITestKitInfo>, default: { ...TEST_KIT_INFO_INITIATE_STATE } },
})

// Form Config ---------------------------------------

import { config } from '../configs/kitConfig'
const form = ref(config)

// ---------------------------------------------------
</script>
