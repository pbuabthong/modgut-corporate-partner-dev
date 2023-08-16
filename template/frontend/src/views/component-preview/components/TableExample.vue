<template>
  <div>
    <Container
      :title="t('template', { th: 'ตัวอย่างคอนเทนเนอร์', en: 'Container Example' })"
      icon="fa-solid fa-box-open"
    >
      <FilterPanel class="tw-mb-3" />
      <DataTable :data="data" :headers="headers" rowHover>
        <template #action="slotProps">
          <div class="tw-text-right">
            <button
              @click="alert(slotProps.datatable.data.id)"
              class="c-btn-slate-light tw-w-8 tw-h-8 tw-rounded-lg tw-shadow"
            >
              <i class="fa-regular fa-pen-to-square"></i>
            </button>
          </div>
        </template>
      </DataTable>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'

import Container from '@/components/Container.vue'
import FilterPanel from '@/components/FilterPanel.vue'
import DataTable from '@/components/DataTable.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import mock from '@/mock/DataTable.json'
const data = ref(mock.data)
const headers = ref(mock.headers)

const alert = (id: number) => {
  window.alert(id)
}
</script>
