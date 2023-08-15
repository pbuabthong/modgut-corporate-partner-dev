<template>
  <div>
    <Container
      :title="t('template', { th: 'ตัวอย่างคอลัมน์คู่', en: '2 Columns Container Example' })"
      type="2Columns"
    >
      <template #left>
        <DataTable :data="data" :headers="headers" size="sm" :paginator="false">
          <template v-for="(_, key) in headers" #[key]="slotProps">
            <div
              v-if="newRowIds.includes(slotProps.meta.data.id)"
              class="tw-font-medium tw-text-rose-500"
            >
              {{ slotProps.meta.data[key] }}
            </div>
          </template>
          <template #action="slotProps">
            <div class="tw-text-right">
              <button v-if="newRowIds.includes(slotProps.meta.data.id)" class="c-btn-rose-text">
                <i class="fa-solid fa-trash-can"></i>
              </button>
            </div>
          </template>
        </DataTable>
      </template>
      <template #right>
        <div
          class="tw-flex tw-flex-col tw-justify-center tw-items-center tw-h-full tw-w-2/3 tw-mx-auto"
        >
          <InputBox
            id="name"
            :label="t('title.affiliationName')"
            placeholder="test"
            class="tw-w-full tw-mb-6"
          />
          <InputBox
            id="type"
            type="dropdown"
            :label="t('title.type')"
            placeholder="test"
            class="tw-w-full"
          />
        </div>
      </template>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { computed, ref } from 'vue'

import Container from '@/components/Container.vue'
import DataTable from '@/components/DataTable.vue'
import InputBox from '@/components/InputBox.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const newRows = ref([
  {
    id: 4,
    name: 'Augusta Cook',
    email: 'lu@wiobe.et',
    phone: '(908) 999-9999',
    address: '1234 Main St, Anytown, USA',
  },
])
import mock from '@/mock/DataTable.json'
const headers = ref(mock.headersShort)

const data = computed(() => [...newRows.value, ...mock.data])
const newRowIds = computed(() => {
  return newRows.value.map((row) => row.id)
})
</script>
