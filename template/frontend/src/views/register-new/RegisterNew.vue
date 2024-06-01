<template>
  <ParentForm v-if="route.name == 'registerNewParent'" @error="errorMessage"></ParentForm>
  <CustomerForm v-else></CustomerForm>
</template>
<script lang="ts" setup>
import { ref } from 'vue';
import CustomerForm from './components/CustomerForm.vue'
import ParentForm from './components/ParentForm.vue'

import { useRoute } from 'vue-router'
const route = useRoute()

const errorMessage = ref()
</script>
