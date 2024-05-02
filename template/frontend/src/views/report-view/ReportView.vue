<template>
  <LoadingScreen v-if="isLoading" />
  <div v-else-if="reportFile">
    <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
      {{ displayMessage.message }}
    </Message>
    <iframe
      id="report"
      :src="reportFile"
      :height="filledHeight"
      :class="{ 'tw-aspect-video': !filledHeight }"
      class="tw-w-full"
    ></iframe>
  </div>
  <div v-else>
    <NoReportAvailable />
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'
import axios from 'axios'

import Message from 'primevue/message'

import LoadingScreen from '@/components/built-in/LoadingScreen.vue'
import NoReportAvailable from './components/NoReportAvailable.vue'

import { getPartnerHostname } from '@/utils/partner'

defineProps({
  filledHeight: { type: String, default: '' },
})
const emit = defineEmits(['loaded'])

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(true)

import { useRoute } from 'vue-router'
const route = useRoute()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

const reportFile = ref()

// Partner Config Data -----------------------------------

import { usePartner } from '@/composables/partner'
const { getPartnerInfo } = usePartner()

async function getReport() {
  try {
    const params = { params: { test_kit_code: route.params.code } }
    const result = await axios.get(`/api/report/response`, params)
    // Get partner info
    const partnerInfo = await getPartnerInfo()
    if (!partnerInfo) throw new Error(t('error.getPartner'))
    const hostname = getPartnerHostname(partnerInfo)
    reportFile.value = `${hostname}/api/report/files/${result.data.file_path}`
    emit('loaded', reportFile.value)
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof Error) {
      displayMessage.value.message = error.message
    } else {
      displayMessage.value.message = t('error.unknown')
    }
    displayMessage.value.isShown = true
  } finally {
    setLoading(false)
  }
}

getReport()
</script>
