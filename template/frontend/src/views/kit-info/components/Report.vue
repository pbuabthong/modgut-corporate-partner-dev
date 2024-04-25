<template>
  <div class="tw-relative">
    <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
      {{ displayMessage.message }}
    </Message>
    <ReportView ref="viewer" :filledHeight="filledHeight" />
    <div
      v-if="isAbleToForward && !forwarded"
      class="tw-absolute -tw-left-8 -tw-right-8 -tw-bottom-7 tw-bg-white"
    >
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
          @click="send"
          id="btn-send"
          :label="t('title.acknowledgedAndSendToDoctor')"
          icon="fa-solid fa-paper-plane"
          buttonType="rightSlash"
          size="large"
          rounded
          :isLoading="isLoading"
          :disabled="isLoading || forwarded"
          class="c-btn-pri"
        ></Button>
      </div>
    </div>
    <Dialog
      type="success"
      :visible="successful"
      :message="t('success.forwardReportToDoctor')"
      noLabel="common.close"
      @close="successful = false"
      centered
      onlyClose
    />
  </div>
</template>
<script lang="ts" setup>
import { ref, onMounted, PropType, watch, computed } from 'vue'

import ReportView from '@/views/report-view/ReportView.vue'
import Button from '@/components/Button.vue'
import Message from 'primevue/message'
import Dialog from '@/components/Dialog.vue'

import { ITestKitInfo, ITestOrder } from '@/types/data'

const props = defineProps({
  kit: { type: Object as PropType<ITestKitInfo>, required: true },
  order: { type: Object as PropType<ITestOrder>, required: true },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

// PDF Viewer ----------------------------------------

const viewer = ref()
const filledHeight = ref()

function getFilledHeight() {
  const viewerElement = viewer.value
  if (!viewerElement) filledHeight.value = '100%'
  const viewerVPosition = viewerElement.$el.getBoundingClientRect().top
  const padding = 60 // TODO: Better way to get padding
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

// Send to Doctor ------------------------------------

import axios, { AxiosError } from 'axios'
import { getCSRFConfig } from '@/utils/auth'

const successful = ref(false)
const forwarded = ref(false)

// Acknowledge and forward report to doctor
async function send() {
  try {
    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // Acknowledge and forward report to doctor
    const body = { hash_code: props.kit.hash_code }
    await axios.put('/api/report/response', body, getCSRFConfig())

    // Set successful
    successful.value = true
    forwarded.value = true
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    }
    displayMessage.value.isShown = true
  } finally {
    setLoading(false)
  }
}

// Update forwarded status by partner_report_status
watch(
  () => props.kit.partner_report_status,
  (status: string | null) => {
    forwarded.value = status === 'Partner Approved Report'
  },
  { immediate: true }
)

// ---------------------------------------------------

// Check doctor --------------------------------------

import { accountAuthStore } from '@/stores/auth'
const isAbleToForward = computed(() => accountAuthStore.permissions.includes('forward_test_report'))

// ---------------------------------------------------
</script>
