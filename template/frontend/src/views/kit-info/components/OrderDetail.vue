<template>
  <div>
    <Container :title="t('title.orderInfo')" bordered>
      <template #headerRight>
        <div class="tw-flex tw-items-center tw-gap-2">
          <Button
            @click="router.push({ query: { section: 'questionnaire' } })"
            v-tooltip.top="{
              value: t('instruction.notRequiredQuestionnaire'),
              disabled: !disabledQuestionnaire,
            }"
            :label="t('title.questionnaire')"
            icon="fa-solid fa-clipboard-question"
            buttonType="rightSlash"
            rounded
            :disabled="disabledQuestionnaire"
            class="c-btn-pri"
          />
          <Button
            @click="router.push({ query: { section: 'report' } })"
            :label="t('title.testReport')"
            icon="fa-solid fa-file-contract"
            buttonType="rightSlash"
            rounded
            :disabled="disabledReportButton"
            class="c-btn-pri"
          />
        </div>
      </template>
      <template #default>
        <div class="tw-grid tw-grid-cols-12 tw-gap-3 tw-items-end">
          <InputBox
            v-for="(field, key) in form"
            :id="key"
            :label="t(field.label)"
            :modelValue="data[key as keyof ITestOrderInfo]"
            :type="field.type"
            :mask="field.mask"
            readOnly
            disabled
            :class="field.span"
          />
        </div>
      </template>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed, ref } from 'vue'

import Container from '@/components/Container.vue'
import Button from '@/components/Button.vue'

import { ITestOrderInfo } from '@/types/data'
import { TEST_ORDER_INFO_INIT_STATE } from '@/assets/default'

const props = defineProps({
  data: {
    type: Object as PropType<ITestOrderInfo>,
    default: { ...TEST_ORDER_INFO_INIT_STATE },
  },
  disabledQuestionnaire: { type: Boolean },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

// Form Config
import { config } from '../configs/orderConfig'
const form = ref(config)

// Report Button ----------------------------------------------------------

import { accountAuthStore } from '@/stores/auth'

const disabledReportButton = computed(() => {
  const hasRightToForward = accountAuthStore.permissions.includes('forward_test_report')
  if (hasRightToForward) return !props.data.show_report2partner_date
  // Disabled for user that's not have 'forward_test_report' permission until show_report2partner_doctor_date is available
  return !props.data.show_report2partner_doctor_date
})

// ------------------------------------------------------------------------
</script>
