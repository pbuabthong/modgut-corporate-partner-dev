<template>
  <Container notitle>
    <Message :displayMessage="displayMessage" />
    <PDFAccordion :id="Number(route.params.id)"/>
  </Container>
  <ConsentWarningDialog
    ref="consentWarningDialog"
    @giveConsent="router.push({ name: 'consentTypes', query: { cid: route.params.id } })"
  />
</template>
<script lang="ts" setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

import PDFAccordion from '../../consent-view/components/PDFAccordion.vue'
import Message from '@/components/Message.vue'
import Container from '@/components/Container.vue'
import ConsentWarningDialog from '../../register-kit/components/ConsentWarningDialog.vue'

defineOptions({ inheritAttrs: false })

defineProps({
  customer_name: { type: String, default: '' },
})

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

// Consent --------------------------------------------------------

const consentWarningDialog = ref()

async function getIsActiveConsent() {
  try {
    const params = { user_id: route.params.id, test_kit_code: route.params.code }
    await axios.get('/api/consent/is_active', { params })
  } catch (error) {
    console.error(`Error getting active consent: ${error}`)
  }
}

onMounted(() => {
  getIsActiveConsent()
})

// ---------------------------------------------------------------
</script>
