<template>
  <Container notitle>
    <Tab :data="tabConfig">
      <DataTable :data="data" :headers="tableHeaders" noorder :paginator="false">
      </DataTable>
    </Tab>
  </Container>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import Tab from '@/components/Tab.vue'
import Container from '@/components/Container.vue'
import DataTable from '@/components/DataTable.vue'

import { tabConfig } from './configs/editConfig'
import { tableData, tableHeaders } from './configs/tableConfig'
const data = ref(tableData)
</script>
