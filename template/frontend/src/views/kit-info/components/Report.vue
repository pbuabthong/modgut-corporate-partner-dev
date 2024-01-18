<template>
  <div>
    <ReportView ref="viewer" :filledHeight="filledHeight" @loaded="getFilledHeight" />
    <div class="tw-absolute -tw-left-8 -tw-right-8 -tw-bottom-[60px] tw-bg-white">
      <div class="tw-bg-pri-950 tw-text-white tw-text-right">
        <button
          @click="toggleExpand"
          class="c-btn-tri tw-px-6 tw-py-3 tw-flex tw-items-center tw-ml-auto"
        >
          <span class="tw-mr-2">{{ isExpanded ? t('common.hide') : t('common.show') }}</span>
          <div :class="{ 'tw-rotate-180': isExpanded }" class="tw-duration-150">
            <i class="fa-solid fa-chevron-up"></i>
          </div>
        </button>
      </div>
      <div v-if="isExpanded" class="tw-p-6 tw-flex tw-items-center tw-justify-between">
        <div>
          <div class="tw-text-lg tw-font-medium tw-mb-2">
            {{ t('instruction.acknowledgedAndSendToDoctor[0]') }}
          </div>
          <div class="tw-text-base">{{ t('instruction.acknowledgedAndSendToDoctor[1]') }}</div>
        </div>
        <Button
          @click=""
          id="btn-send"
          :label="t('title.acknowledgedAndSendToDoctor')"
          icon="fa-solid fa-paper-plane"
          buttonType="rightSlash"
          size="large"
          rounded
          class="c-btn-pri"
        ></Button>
      </div>
    </div>
  </div>
</template>
<script lang="ts" setup>
import { ref, onMounted, PropType } from 'vue'

import ReportView from '@/views/report-view/ReportView.vue'
import Button from '@/components/Button.vue'

defineProps({
  order: { type: Object as PropType<ITestOrder>, required: true },
})

import { useI18n } from 'vue-i18n'
import { ITestOrder } from '@/types/data'
const { t } = useI18n()

// PDF Viewer ----------------------------------------

const viewer = ref()
const filledHeight = ref('100%')

function getFilledHeight() {
  const viewerElement = viewer.value
  if (!viewerElement) filledHeight.value = '100%'
  const viewerVPosition = viewerElement.$el.getBoundingClientRect().top
  const padding = 60 // TODO: Better way to get padding
  console.log(viewerVPosition)
  filledHeight.value = `${window.innerHeight - viewerVPosition - padding}px`
}

onMounted(() => getFilledHeight())

// ---------------------------------------------------

// Expandable ----------------------------------------

const isExpanded = ref(false)

function toggleExpand() {
  isExpanded.value = !isExpanded.value
}

// ---------------------------------------------------
</script>
