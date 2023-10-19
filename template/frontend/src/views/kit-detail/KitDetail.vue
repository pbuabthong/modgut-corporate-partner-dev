<template>
  <Container notitle>
    <Tab :tabs="tabs" :active="(route.query.section as string)" @changeTab="changeTab" />
  </Container>
</template>

<script setup lang="ts">
import { ref } from 'vue'

import Container from '@/components/Container.vue'
import Tab from '@/components/Tab.vue'

import { useRoute, useRouter } from 'vue-router'
const route = useRoute()
const router = useRouter()

// Tabs ---------------------------------------------

import { config } from './configs/kitConfig'
const tabs = ref(config)

function changeTab(key: string) {
  router.replace({ query: { section: key } })
}

if (!route.query.section) changeTab('detail')

// ---------------------------------------------------
</script>
