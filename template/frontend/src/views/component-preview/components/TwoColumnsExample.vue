<template>
  <div>
    <Container
      :title="t('template', { th: 'ตัวอย่างคอลัมน์คู่', en: '2 Columns Container Example' })"
      type="2Columns"
      icon="fa-solid fa-object-ungroup"
    >
      <template #subtitle>
        {{ t('template', { th: 'ตัวอย่างการใช้ซับไตเติ้ล', en: 'Example of subtitle usage' }) }}
      </template>
      <template #left>
        <div class="tw-mb-6">
          <InlineDisplay :title="t('title.partnerName')">
            <div class="tw-font-medium">Rosa Wagner</div>
          </InlineDisplay>
          <TitleBox :title="t('title.dataBeforeChange')" class="tw-my-6" />
          <InlineDisplay :title="t('title.role')">
            <div class="tw-font-medium">BML Manager</div>
            <div class="tw-text-xs tw-text-slate-500">Super Admin</div>
          </InlineDisplay>
        </div>
        <DataTable :data="data" :headers="headers" size="sm" :paginator="false">
          <template v-for="(_, key) in headers" #[key]="slotProps">
            <div
              v-if="newRowIds.includes(slotProps.datatable.data.id)"
              class="tw-font-medium tw-text-rose-500"
            >
              {{ slotProps.datatable.data[key] }}
            </div>
          </template>
          <template #action="slotProps">
            <div v-if="newRowIds.includes(slotProps.datatable.data.id)" class="tw-text-right">
              <button class="c-btn-rose-text">
                <i class="fa-solid fa-trash-can"></i>
              </button>
            </div>
          </template>
        </DataTable>
      </template>
      <template #right>
        <div class="tw-flex tw-flex-col tw-h-full tw-gap-6">
          <div class="tw-w-2/3 tw-mx-auto">
            <InputBox
              id="name"
              :label="t('title.affiliateName')"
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
          <div class="tw-flex tw-justify-end tw-gap-3 tw-mt-auto">
            <Button
              :label="t('common.cancel')"
              icon="fa-solid fa-xmark"
              rounded
              buttonType="rightSlash"
              class="c-btn-slate"
            />
            <Button
              @click="dialogVisible = true"
              :label="t('common.done')"
              icon="fa-solid fa-floppy-disk"
              rounded
              buttonType="rightSlash"
              class="c-btn-pri"
            />
          </div>
        </div>
        <Dialog v-model:visible="dialogVisible">
          <template #body>
            <div class="tw-text-center">
              twice coach stage land frequently allow poor stove simple bend trade yard hope flat
              family creature wish thank mill sell exercise cattle nest typical
            </div>
          </template>
        </Dialog>
      </template>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { computed, ref } from 'vue'

import Container from '@/components/Container.vue'
import DataTable from '@/components/DataTable.vue'
import InputBox from '@/components/InputBox.vue'
import InlineDisplay from '@/components/InlineDisplay.vue'
import TitleBox from '@/components/TitleBox.vue'
import Dialog from '@/components/Dialog.vue'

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
import mock from '@/mocks/DataTable.json'
const headers = ref(mock.headersShort)

const data = computed(() => [...newRows.value, ...mock.data])
const newRowIds = computed(() => {
  return newRows.value.map((row) => row.id)
})

const dialogVisible = ref(false)
</script>
