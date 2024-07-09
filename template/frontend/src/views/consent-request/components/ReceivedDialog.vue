<template>
  <Dialog :visible="receivedNotify" type="success">
    <div class="tw-text-center tw-text-lg tw-font-medium">
      {{ t('success.consentAcceptedByCustomer') }}
    </div>
    <template #action>
      <div class="tw-text-center">
        <Button
          @click="router.push({ name: 'registerKit', query: { cid: route.query.cid } })"
          :label="t('common.next')"
          icon="fa-solid fa-caret-right"
          rounded
          buttonType="rightSlash"
          class="c-btn-pri"
        />
      </div>
    </template>
  </Dialog>
</template>
<script lang="ts" setup>
import Dialog from '@/components/Dialog.vue'
import Button from '@/components/Button.vue'

defineProps({
  receivedNotify: { type: Boolean, required: true, default: false },
})

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()
</script>
