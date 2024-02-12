<template>
  <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
    {{ displayMessage.message }}
  </Message>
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
            <DisplayRoleTags
              :key="displayRoleKey"
              :displayRoleList="displayRoleList[slotProps.data.title as keyof typeof displayRoleList] || []"
              :systemRoleName="slotProps.data.title"
              :addAble="slotProps.data.addAble"
              :isInitLoading="isLoading"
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
import DisplayRoleTags from './DisplayRoleTags.vue'
import Message from 'primevue/message'

import { tableTitles, tableHeaders, tableData } from '../configs/roleConfig.ts'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const titles = ref(tableTitles)
const headers = ref(tableHeaders)
const data = ref(tableData)

// Loading State ---------------------------------------

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(true)

// Get display role list -------------------------------

import axios, { AxiosError } from 'axios'
import { IDisplayMessage } from '@/types'
import { INITIAL_DISPLAY_STATE } from '@/assets/default'

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

const displayRoleList = ref<{ [key: string]: { name: string; deletable: boolean }[] }>({})
const displayRoleKey = ref(0)

const displayMessage = ref<IDisplayMessage>({ ...INITIAL_DISPLAY_STATE })

async function initDisplayRoleList() {
  try {
    const result = await axios.get('/api/staff_account/role/display')
    displayRoleList.value = result.data
    // Append system role in front of display role list if no display role exists
    Object.entries(displayRoleList.value).forEach(([key, value]) => {
      if (!value.length) value.push({ name: key, deletable: false })
    })
    displayRoleKey.value++
    setLoading(false)
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    } else {
      displayMessage.value.message = t('error.unknown')
    }
    displayMessage.value.isShown = true
  }
}

initDisplayRoleList()

// -----------------------------------------------------
</script>
