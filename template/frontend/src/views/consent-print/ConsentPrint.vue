<template>
  <div>
    <div class="tw-flex tw-justify-between tw-items-center tw-mb-6">
      <Button
        @click="router.push({ name: 'registerNew' })"
        buttonType="leftSlash"
        :label="t('common.previous')"
        icon="fa-solid fa-caret-left"
        rounded
        class="c-btn-slate"
      />
      <Button
        @click="print()"
        :label="t('common.print')"
        size="large"
        icon="fa-solid fa-print"
        class="c-btn-pri"
      />
      <Button
        @click=""
        buttonType="rightSlash"
        :label="t('common.next')"
        icon="fa-solid fa-caret-right"
        rounded
        :disabled="!printed"
        class="c-btn-pri"
      />
    </div>
    <iframe id="consent" :src="consentFile" class="tw-w-full tw-aspect-video"></iframe>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'
import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

// TODO: Receive from API
const consentFile = '/consent/adult_th.pdf'
const printed = ref(false)

function print() {
  const iframeElement = document.getElementById('consent') as HTMLIFrameElement
  iframeElement.contentWindow?.print()
  printed.value = true
}
</script>
