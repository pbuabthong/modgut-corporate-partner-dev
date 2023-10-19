<template>
  <div>
    <Container v-if="currentSection !== 'detail'" notitle>
      <Tab :tabs="tabs" :active="(route.query.section as string)" @changeTab="changeTab" />
    </Container>
    <Component :is="currentComponent" />
  </div>
</template>
<script setup lang="ts">
import { ref, computed } from 'vue'

import Container from '@/components/Container.vue'
import Tab from '@/components/Tab.vue'
import Detail from './components/Detail.vue'
import Questionnaire from './components/Questionnaire.vue'
import Report from './components/Report.vue'
import Consent from './components/Consent.vue'

import { useRoute, useRouter } from 'vue-router'
const route = useRoute()
const router = useRouter()

// Tabs ---------------------------------------------

const tabComponents = {
  detail: Detail,
  questionnaire: Questionnaire,
  report: Report,
  consent: Consent,
}

import { tabConfig } from './configs/kitConfig'
const tabs = ref(tabConfig)

const currentSection = computed(() => route.query.section as keyof typeof tabs.value)
const currentComponent = computed(() => tabComponents[currentSection.value])

function changeTab(key: string) {
  router.replace({ query: { section: key } })
}

if (!route.query.section) changeTab('detail')

// --------------------------------------------------
</script>
