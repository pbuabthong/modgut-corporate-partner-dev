<template>
  <div>
    <Container :title="t('title.orderInfo')" bordered>
      <template #headerRight>
        <div class="tw-flex tw-items-center tw-gap-2">
          <Button
            :label="t('title.questionnaire')"
            icon="fa-solid fa-clipboard-question"
            buttonType="rightSlash"
            rounded
            class="c-btn-pri"
          />
          <Button
            :label="t('title.testReport')"
            icon="fa-solid fa-file-contract"
            buttonType="rightSlash"
            rounded
            class="c-btn-pri"
          />
        </div>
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
import Button from '@/components/Button.vue'

import { ITestOrderInfo } from '@/types/data'
import { TEST_ORDER_INFO_INITIATE_STATE } from '@/assets/default'

defineProps({
  data: { type: Object as PropType<ITestOrderInfo>, default: { ...TEST_ORDER_INFO_INITIATE_STATE } },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Form Config
import { config } from '../configs/orderConfig'
const form = ref(config)
</script>
