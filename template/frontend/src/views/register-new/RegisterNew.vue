<template>
  <ParentForm v-if="route.name == 'registerNewParent'" @error="setErrorMessage"></ParentForm>
  <CustomerForm v-else :errorMessage="errorMessage"></CustomerForm>
</template>
<script lang="ts" setup>
import { ref } from 'vue'

import CustomerForm from './components/CustomerForm.vue'
import ParentForm from './components/ParentForm.vue'

import { useRoute } from 'vue-router'
const route = useRoute()

const errorMessage = ref<string | undefined>()

const setErrorMessage = (message: string) => {
  errorMessage.value = message
}
</script>
