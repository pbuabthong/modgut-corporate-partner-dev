<template>
  <div>
    <Container :title="t('title.kitRegisteredInfo')" bordered>
      <template #headerRight>
        <CButton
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
          :id="(key as string)"
          :type="field.type"
          :label="t(field.label)"
          :modelValue="formatData(data, key as keyof ITestKitInfo)"
          :options="field.options"
          readOnly
          disabled
          :class="field.span"
        >
          <template #suffixButton v-if="key === 'test_package'">
            <Button
              v-tooltip="`${data.test_package.package_id} - ${data.test_package.package_name}`"
              class="tw-cursor-default active:tw-scale-100 active:tw-bg-pri-900"
            >
              <i class="fa-solid fa-info"></i>
            </Button>
          </template>
        </InputBox>
      </div>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { ref, PropType } from 'vue'

import Container from '@/components/Container.vue'
import InputBox from '@/components/InputBox.vue'
import CButton from '@/components/Button.vue'
import Button from 'primevue/button'

import { ITestKitInfo } from '@/types/data'
import { TEST_KIT_INFO_INIT_STATE } from '@/defaults'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

defineProps({
  data: {
    type: Object as PropType<ITestKitInfo>,
    default: JSON.parse(JSON.stringify(TEST_KIT_INFO_INIT_STATE)) as ITestKitInfo,
  },
})

// Form Config ---------------------------------------

import { config } from '../configs/kitConfig'
const form = ref(config)

// ---------------------------------------------------

// Data ----------------------------------------------

function formatData(data: ITestKitInfo, key: keyof ITestKitInfo) {
  switch (key) {
    case 'test_package':
      return data.test_package.package_name
    default:
      return data[key]
  }
}

// ---------------------------------------------------
</script>
