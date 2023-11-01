<template>
  <Container
    bordered
    v-for="(title, keyTitle) in titles"
    :title="title.title"
    :icon="title.icon"
  >
    <div v-for="(col, keyCol) in headers">
      <DataTable v-if="keyCol == keyTitle" :data="data" :headers="col" noorder :paginator="false" />
    </div>
  </Container>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import Container from '@/components/Container.vue'
import DataTable from '@/components/DataTable.vue'

import { tableTitles, tableHeaders, tableData } from '../configs/roleConfig.ts'
const titles = ref(tableTitles)
const headers = ref(tableHeaders)
const data = ref(tableData)

</script>
