<template>
  <Container
    bordered
    v-for="(title, keyTitle) in titles"
    :title="t(title.title)"
    :icon="title.icon"
  >
    <div v-for="(col, keyCol) in headers">
      <DataTable
        v-if="keyCol == keyTitle"
        :data="data"
        :headers="col"
        :paginator="false"
        noorder
        simpleSlot
        center
        :sortable="false"
      >
        <template v-slot="slotProps">
          <div v-if="slotProps.data === true">
            <i class="fa-solid fa-circle-check tw-text-xl tw-text-emerald-500"></i>
          </div>
          <div v-else-if="slotProps.data === false">
            <i class="fa-solid fa-circle-xmark tw-text-xl tw-text-slate-400"></i>
          </div>
          <div v-else-if="typeof slotProps.data === 'object'">
            <DisplayRoleTag
              :displayRoleList="slotProps.data"
              :systemRoleName="slotProps.data.title"
              :addAble="slotProps.data.addAble"
            />
          </div>
          <div v-else>{{ t(slotProps.data) }}</div>
        </template>
      </DataTable>
    </div>
  </Container>
</template>
<script setup lang="ts">
import { ref } from 'vue'

import Container from '@/components/Container.vue'
import DataTable from '@/components/DataTable.vue'
import DisplayRoleTag from './DisplayRoleTag.vue'

import { tableTitles, tableHeaders, tableData } from '../configs/roleConfig.ts'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const titles = ref(tableTitles)
const headers = ref(tableHeaders)
const data = ref(tableData)
</script>
