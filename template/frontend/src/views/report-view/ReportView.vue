<template>
  <div>
    <iframe id="report" :src="reportFile" class="tw-w-full tw-aspect-video"></iframe>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'
import axios from 'axios'

import { useI18n } from 'vue-i18n'

import { useRoute } from 'vue-router'
const route = useRoute()

const reportFile = ref()

async function getReport() {
  try {
    const params = {
      params: {
        uidb64: route.params.uidb64,
        test_kit_code: route.params.code,
      },
    }
    // const result = await axios.get(`/api/report/response`, params)
    reportFile.value = '/report/report.pdf'
    // reportFile.value = `http://${import.meta.env.VITE_WEB_URL}/api/report/files/${result.data.file_path}`
  } catch (error) {
    console.log(error)
  }
}
getReport()
</script>
