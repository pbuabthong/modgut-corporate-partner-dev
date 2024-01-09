<template>
  <div>
    <Container :title="t('title.kitRegisteredInfo')" bordered>
      <template #headerRight>
        <Button
          @click="router.push({ query: { section: 'consent' } })"
          :label="t('title.consent')"
          icon="fa-solid fa-file-pdf"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </template>
      <div class="tw-grid tw-grid-cols-12 tw-gap-3 tw-items-end">
        <InputBox
          v-for="(field, key) in form"
          :id="key"
          :type="field.type"
          :label="t(field.label)"
          :modelValue="data[key as keyof ITestKitInfo]"
          readOnly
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
import { TEST_KIT_INFO_INIT_STATE } from '@/assets/default'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

defineProps({
  data: { type: Object as PropType<ITestKitInfo>, default: { ...TEST_KIT_INFO_INIT_STATE } },
})

// Form Config ---------------------------------------

import { config } from '../configs/kitConfig'
const form = ref(config)

// ---------------------------------------------------
</script>
