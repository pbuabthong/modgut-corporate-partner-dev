<template>
  <FormOTP :hidden="!formOTP_status" @sendOtp="sendOtp" />
  <FormVerify :hidden="formOTP_status" @sendOtp="sendOtp" :counting="counting" />
  <InputGroup></InputGroup>
</template>
<script lang="ts" setup>
import { ref } from 'vue'
import FormOTP from './components/FormOTP.vue'
import FormVerify from './components/FormVerify.vue'

const formOTP_status = ref(true)
const counting = ref(false)

function sendOtp() {
  if (formOTP_status.value) formOTP_status.value = false
  counting.value = !counting.value
}
</script>
