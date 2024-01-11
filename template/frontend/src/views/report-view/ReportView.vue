<template>
  <LoadingScreen v-if="isLoading" />
  <div v-else-if="reportFile">
    <iframe id="report" :src="reportFile" class="tw-w-full tw-aspect-video"></iframe>
  </div>
  <div v-else>
    <NoReportAvailable />
  </div>
</template>
<script lang="ts" setup>
import LoadingScreen from '@/components/built-in/LoadingScreen.vue'
import { useLoading } from '@/composables/loading'
const { isLoading } = useLoading()
import { ref } from 'vue'
import axios from 'axios'
import NoReportAvailable  from './components/NoReportAvailable.vue'
import { useRoute } from 'vue-router'
const route = useRoute()

const reportFile = ref()

async function getReport() {
  try {
    const params = {
      params: {
        test_kit_code: route.params.code,
      },
    }
    const result = await axios.get(`/api/report/response`, params)
    if(!result.data.hasOwnProperty('msg')) {
      reportFile.value = `${import.meta.env.VITE_WEB_URL}/api/report/files/${result.data.file_path}`
      isLoading.value = false
    }
  } catch (error) {
    console.log(error)
    isLoading.value = false
  }
}
getReport()
</script>
