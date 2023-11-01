<template>
  <Container notitle>
    <Tab :tabs="tabs" :active="(route.query.section as string)" @changeTab="changeTab" />
  </Container>
  <Component :is="currentComponent"/>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import Container from '@/components/Container.vue'
import RoleSetting from './components/RoleSetting.vue'
import WebSetting from './components/WebSetting.vue'
import Tab from '@/components/Tab.vue'

import { useRoute, useRouter } from 'vue-router'
const route = useRoute()
const router = useRouter()

const tabComponents = {
  role : RoleSetting,
  website : WebSetting
}

import { tabConfig } from './configs/settingConfig.ts'
const tabs = ref(tabConfig)

const currentSection = computed(() => route.query.section as keyof typeof tabs.value)
const currentComponent = computed(() => tabComponents[currentSection.value])

function changeTab(key: string){
  router.replace({ query: { section: key } })
}

if (!route.query.section) changeTab('roleSetting')

</script>
