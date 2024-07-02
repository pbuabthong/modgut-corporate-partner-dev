<template>
  <div>
    <Message v-if="alreadyGiven" severity="warn" :closable="false">
      {{ t('instruction.alreadyGivenConsent') }}
    </Message>
    <Message v-else severity="success" :closable="false">
      {{ t('instruction.givenConsentSuccessful') }}
    </Message>
    <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
      {{ displayMessage.message }}
    </Message>
    <PDFAccordion :id="Number(route.params.customer_id)"/>
  </div>
</template>

<script lang="ts" setup>
import { ref } from 'vue'

import PDFAccordion from '../consent-view/components/PDFAccordion.vue'
import Message from 'primevue/message'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRoute } from 'vue-router'
const route = useRoute()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

// Already Given Consent -----------------------------

const alreadyGiven = ref(!!(route.query.given as string))

// ---------------------------------------------------
</script>
