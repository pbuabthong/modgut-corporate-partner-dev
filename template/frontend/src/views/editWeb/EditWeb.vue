<template>
  <Container notitle>
    <Tab :tabs="tabs" />
  </Container>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import Container from '@/components/Container.vue'
import Tab from '@/components/Tab.vue'

import { config } from './configs/editConfig'
const tabs = ref(config)
</script>
