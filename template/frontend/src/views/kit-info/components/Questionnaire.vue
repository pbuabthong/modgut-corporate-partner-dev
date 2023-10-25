<template>
    <div>
        <Container :title="t('title.questionnaire')" bordered>
        
      <template #headerRight>
        <ProgressBar :value="50"/>
      </template>
      <template #default>
        <div class="tw-grid tw-grid-cols-12 tw-gap-3">
          <InputBox
            v-for="(field, key) in form"
            :id="key"
            :label="t(field.label)"
            :modelValue="data[key as keyof ITestOrderInfo]"
            :type="field.type"
            :mask="field.mask"
            disabled
            :class="field.span"
          />
        </div>
      </template>
    </Container>
        
    </div>
</template>
<script lang="ts" setup>
import { PropType, ref } from 'vue'
import Container from '@/components/Container.vue'
import { ITestOrderInfo } from '@/types/data'
import { TEST_ORDER_INFO_INITIATE_STATE } from '@/assets/default'
import ProgressBar from '@/components/ProgressBar.vue'
import { useI18n } from 'vue-i18n'
const { t } = useI18n()

defineProps({
  data: {
    type: Object as PropType<ITestOrderInfo>,
    default: { ...TEST_ORDER_INFO_INITIATE_STATE },
  },
})

import { config } from '../configs/qtnConfig'
const form = ref(config)
</script>
