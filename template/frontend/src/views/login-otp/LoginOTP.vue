<template>
  <FormVerify v-if="isRequestSent" @sendOTP="handleSentOTP" :refCode="refCode" :isCounting="isCounting" />
  <FormOTP v-else @sendOTP="handleSentOTP" />
</template>
<script lang="ts" setup>
import { ref } from 'vue'

import FormOTP from './components/FormOTP.vue'
import FormVerify from './components/FormVerify.vue'

import { useDirty } from '@/composables/dirty'
const { isDirty, setDirty } = useDirty()

const isRequestSent = ref(false)
const isCounting = ref(false)
const refCode = ref('')

function handleSentOTP() {
  if (!isDirty.value) setDirty()
  if (!isRequestSent.value) isRequestSent.value = true
  refCode.value = '123456' // TODO: Get ref code from API
  isCounting.value = !isCounting.value
}
</script>
