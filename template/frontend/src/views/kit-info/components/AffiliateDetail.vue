<template>
  <div>
    <Container :title="t('title.customerAffiliates')" bordered>
      <div class="tw-grid tw-grid-cols-12 tw-gap-3 tw-items-end">
        <InputBox
          v-for="(field, key) in form"
          :id="key"
          :type="field.type"
          :label="t(field.label)"
          :modelValue="getData(key as keyof ITestKitAffiliateInfo)"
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

import { ITestKitAffiliateInfo } from '@/types/data'
import { TEST_KIT_AFFILIATE_INFO_INIT_STATE } from '@/assets/default'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const props = defineProps({
  data: {
    type: Object as PropType<ITestKitAffiliateInfo>,
    default: { ...TEST_KIT_AFFILIATE_INFO_INIT_STATE },
  },
})

// Form Config ---------------------------------------

import { config } from '../configs/affiliateKitConfig'
const form = ref(config)

// ---------------------------------------------------

// Data ----------------------------------------------

function getData(key: keyof ITestKitAffiliateInfo) {
  switch (key) {
    case 'affiliate':
      return t('template', { ...props.data[key] })
    default:
      return props.data[key]
  }
}

// ---------------------------------------------------
</script>
