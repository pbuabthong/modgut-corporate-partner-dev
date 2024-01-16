<template>
  <Dialog v-model:visible="visible" type="warning" noLabel="common.cancel" yesLabel="common.save">
    <div v-if="!isLoading" class="tw-text-center">
      <div class="tw-mb-6">
        {{ t('instruction.noActiveConsent') }}
      </div>
    </div>
    <div v-else>
      <div class="tw-flex tw-items-center tw-gap-3 tw-justify-center tw-text-lg">
        <i class="fa-solid fa-spinner tw-animate-spin"></i>
        {{ t('instruction.checkingConsentStatus') }}
      </div>
    </div>
    <template #action>
      <div v-if="isLoading"></div>
      <template v-else>
        <div class="tw-text-center tw-mt-6">
          <template v-if="route.query.consented">
            <Button
              @click="emit('recheckConsent')"
              :label="t('title.consentRefresh')"
              icon="fa-solid fa-file-circle-check"
              rounded
              size="large"
              buttonType="leftSlash"
              class="c-btn-amber"
            />
            <div class="tw-my-6">{{ t('common.or') }}</div>
          </template>
          <Button
            @click="emit('giveConsent')"
            :label="route.query.consented ? t('title.consentRe-request') : t('title.consentGive')"
            :icon="route.query.consented ? 'fa-solid fa-arrow-rotate-left' : 'fa-solid fa-file'"
            rounded
            size="large"
            buttonType="leftSlash"
            class="c-btn-slate"
          />
        </div>
      </template>
    </template>
  </Dialog>
</template>
<script lang="ts" setup>
import { ref } from 'vue'

import Dialog from '@/components/Dialog.vue'
import Button from '@/components/Button.vue'

defineProps({
  isLoading: { type: Boolean },
})
const emit = defineEmits(['giveConsent', 'recheckConsent'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRoute } from 'vue-router'
const route = useRoute()

const visible = ref(false)

defineExpose({ visible })
</script>
