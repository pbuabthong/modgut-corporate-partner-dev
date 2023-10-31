<template>
  <div>
    <Quesionnaire
      :customer="testKitRegistrationStore.customer"
      :hashCode="testKitRegistrationStore.registration.hash_code"
    />
  </div>
</template>
<script lang="ts" setup>
import { testKitRegistrationStore } from '@/stores/kit'
import Quesionnaire from '@/views/kit-info/components/Questionnaire.vue'
</script>
