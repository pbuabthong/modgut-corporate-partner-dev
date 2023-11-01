<template>
  <div
    v-if="isEstimatedStatus(data.status)"
    :class="getEstimatedClasses(data.estimate_date).color"
    class="tw-flex tw-items-center"
  >
    <div>
      <div class="tw-font-medium">{{ data.status }}</div>
      <div class="tw-text-sm">
        {{
          t('instruction.reportDateDiff', {
            diff: getEstimatedDiff(data.estimate_date),
          })
        }}
      </div>
    </div>
  </div>
  <div v-else>{{ data.status }}</div>
</template>
<script lang="ts" setup>
import { PropType } from 'vue'
import dayjs from 'dayjs'

import { ESTIMATED_STATUSES } from '@/assets/default'
import { TEST_KIT_DT_INITIATE_STATE } from '@/assets/default'

import { ITestKitDT } from '@/types/data'

defineProps({
  data: { type: Object as PropType<ITestKitDT>, default: TEST_KIT_DT_INITIATE_STATE },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Check if status use estimated date
function isEstimatedStatus(status: string) {
  return ESTIMATED_STATUSES.includes(status)
}

// Get estimated report date difference
function getEstimatedDiff(estimateDate: string) {
  const estimate = dayjs(estimateDate)
  const today = dayjs()
  const diff = estimate.diff(today, 'day')
  return diff
}

// Get classes for each estimated range of time
function getEstimatedClasses(estimateDate: string) {
  const diff = getEstimatedDiff(estimateDate)
  if (diff <= 3) return { color: 'tw-text-rose-500' }
  if (diff <= 10) return { color: 'tw-text-amber-500' }
  else return { color: '' }
}
</script>
