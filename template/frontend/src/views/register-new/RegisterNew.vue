<template>
  <ParentForm v-if="route.name == 'registerNewParent'"></ParentForm>
  <CustomerForm v-else></CustomerForm>
</template>
<script lang="ts" setup>
import CustomerForm from './components/CustomerForm.vue'
import ParentForm from './components/ParentForm.vue'

import { useRoute } from 'vue-router'
const route = useRoute()
</script>
