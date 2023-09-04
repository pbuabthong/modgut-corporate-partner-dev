<template>
  <div>
    <div class="tw-flex tw-justify-between tw-items-center tw-mt-6">
      <Button
        @click="router.go(-1)"
        buttonType="leftSlash"
        :label="t('common.previous')"
        icon="fa-solid fa-caret-left"
        rounded
        class="c-btn-slate"
      />
      <Button
        buttonType="rightSlash"
        :label="t('common.next')"
        icon="fa-solid fa-caret-right"
        rounded
        class="c-btn-pri"
      />
    </div>
  </div>
</template>
<script lang="ts" setup>
import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()
</script>
