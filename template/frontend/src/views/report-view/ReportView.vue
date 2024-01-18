<template>
  <LoadingScreen v-if="isLoading" />
  <div v-else-if="reportFile">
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

import LoadingScreen from '@/components/built-in/LoadingScreen.vue'
import NoReportAvailable from './components/NoReportAvailable.vue'

defineProps({
  filledHeight: { type: String, default: '' },
})
const emit = defineEmits(['loaded'])

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(true)

import { useRoute } from 'vue-router'
const route = useRoute()

const reportFile = ref()

async function getReport() {
  try {
    const params = { params: { test_kit_code: route.params.code } }
    const result = await axios.get(`/api/report/response`, params)
    reportFile.value = `${import.meta.env.VITE_WEB_URL}/api/report/files/${result.data.file_path}`
    emit('loaded', reportFile.value)
  } catch (error) {
    console.log(error)
  } finally {
    setLoading(false)
  }
}
getReport()
</script>
